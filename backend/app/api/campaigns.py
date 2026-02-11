from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models import Campaign, MetricEvent
from app.db.session import get_db
from app.schemas.campaigns import CampaignApprove, CampaignCreate
from app.services.campaign_planner import build_campaign_plan

router = APIRouter()


@router.post('')
def create_campaign(payload: CampaignCreate, db: Session = Depends(get_db)):
    campaign = Campaign(
        id=payload.id,
        name=payload.name,
        goal=payload.goal,
        segment_filter_json=payload.segment_filter,
        status='draft',
    )
    db.merge(campaign)
    db.merge(MetricEvent(id=f'evt-campaign-create-{payload.id}', event_name='campaign.created', campaign_id=payload.id))
    db.commit()
    return {'campaign_id': payload.id, 'status': 'draft'}


@router.post('/{campaign_id}/plan')
def plan_campaign(campaign_id: str, db: Session = Depends(get_db)):
    campaign = db.get(Campaign, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail='Campaign not found')
    return build_campaign_plan(campaign_id=campaign_id, segment_filter=campaign.segment_filter_json)


@router.post('/{campaign_id}/approve')
def approve_campaign(campaign_id: str, payload: CampaignApprove, db: Session = Depends(get_db)):
    campaign = db.get(Campaign, campaign_id)
    if not campaign:
        raise HTTPException(status_code=404, detail='Campaign not found')
    campaign.status = 'approved'
    campaign.approved_by = payload.approved_by
    db.merge(campaign)
    db.merge(MetricEvent(id=f'evt-campaign-approved-{campaign_id}', event_name='campaign.approved', campaign_id=campaign_id))
    db.commit()
    return {'campaign_id': campaign_id, 'status': 'approved', 'approved_by': payload.approved_by}
