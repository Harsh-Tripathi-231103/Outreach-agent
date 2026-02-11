from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models import SegmentationScore, YouthProfile
from app.db.session import get_db
from app.schemas.leads import LeadCreate, LeadScoreResponse
from app.services.scoring import heuristic_score

router = APIRouter()


@router.post('')
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)):
    lead = YouthProfile(
        id=payload.id,
        first_name=payload.first_name,
        age_band=payload.age_band,
        district_code=payload.district_code,
        preferred_language=payload.preferred_language,
        digital_literacy_level=payload.digital_literacy_level,
        consent_sms=payload.consent_sms,
        consent_whatsapp=payload.consent_whatsapp,
        consent_email=payload.consent_email,
        consent_voice=payload.consent_voice,
        consent_ts=datetime.utcnow(),
    )
    db.merge(lead)
    db.commit()
    return {'lead_id': payload.id, 'status': 'created'}


@router.post('/{lead_id}/score', response_model=LeadScoreResponse)
def score_lead(lead_id: str, db: Session = Depends(get_db)):
    lead = db.get(YouthProfile, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    score, rationale, action = heuristic_score(lead)
    row = SegmentationScore(
        id=f'score-{lead_id}',
        lead_id=lead_id,
        cluster_id='c1',
        cluster_label='high_need_high_potential',
        propensity_score=score,
        rationale_json={'reasons': rationale},
        model_version='heuristic_v1',
    )
    db.merge(row)
    db.commit()

    return LeadScoreResponse(
        lead_id=lead_id,
        propensity_score=score,
        recommended_next_action=action,
        rationale=rationale,
        model_version='heuristic_v1',
    )
