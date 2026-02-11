from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.models import Campaign, MetricEvent, YouthProfile
from app.db.session import get_db
from app.integrations.base import ProviderError
from app.integrations.provider_factory import get_provider
from app.services.localization import render_template

router = APIRouter()


class SendMessageRequest(BaseModel):
    campaign_id: str
    lead_id: str
    channel: str
    template_key: str
    values: dict[str, str]


@router.post('/send')
def send_campaign_message(payload: SendMessageRequest, db: Session = Depends(get_db)):
    campaign = db.get(Campaign, payload.campaign_id)
    if not campaign or campaign.status != 'approved':
        raise HTTPException(status_code=400, detail='Campaign must be approved before sending')

    lead = db.get(YouthProfile, payload.lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    if lead.opt_out_ts is not None:
        raise HTTPException(status_code=400, detail='Lead has opted out')

    channel_consent = {
        'sms': lead.consent_sms,
        'whatsapp': lead.consent_whatsapp,
        'email': lead.consent_email,
        'voice': lead.consent_voice,
        'voice_task': lead.consent_voice,
    }
    if not channel_consent.get(payload.channel, False):
        raise HTTPException(status_code=400, detail='No consent for selected channel')

    content = render_template(payload.template_key, payload.values)
    try:
        provider = get_provider(payload.channel)
        provider_result = provider.send_message(payload.channel, payload.lead_id, content, {'campaign_id': payload.campaign_id})
    except ProviderError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    db.merge(MetricEvent(
        id=f"evt-msg-sent-{payload.campaign_id}-{payload.lead_id}-{payload.channel}",
        event_name='campaign.message.sent',
        lead_id=payload.lead_id,
        campaign_id=payload.campaign_id,
        channel=payload.channel,
        props_json=provider_result,
    ))
    db.commit()
    return {'status': 'sent', 'provider_result': provider_result}
