from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.models import MetricEvent, OnboardingCase, YouthProfile
from app.db.session import get_db
from app.services.rag_service import answer_faq

router = APIRouter()

VALID_STATES = [
    'registration_started',
    'eligibility_check',
    'docs_pending',
    'orientation_pending',
    'confirmed',
    'retained_followup',
    'abandoned',
]


class OnboardingStartRequest(BaseModel):
    lead_id: str
    program_id: str | None = None


class OnboardingStepRequest(BaseModel):
    state: str
    current_step: str


@router.post('/start')
def start_onboarding(payload: OnboardingStartRequest, db: Session = Depends(get_db)):
    lead = db.get(YouthProfile, payload.lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail='Lead not found')

    case = OnboardingCase(
        id=f'onb-{payload.lead_id}',
        lead_id=payload.lead_id,
        program_id=payload.program_id,
        state='registration_started',
        current_step='registration',
        step_status_json={'registration': 'in_progress'},
    )
    db.merge(case)
    db.merge(MetricEvent(id=f'evt-onb-start-{payload.lead_id}', event_name='onboarding.started', lead_id=payload.lead_id))
    db.commit()
    return {'case_id': case.id, 'state': case.state}


@router.post('/{case_id}/step')
def update_step(case_id: str, payload: OnboardingStepRequest, db: Session = Depends(get_db)):
    case = db.get(OnboardingCase, case_id)
    if not case:
        raise HTTPException(status_code=404, detail='Onboarding case not found')
    if payload.state not in VALID_STATES:
        raise HTTPException(status_code=400, detail='Invalid state')

    status = case.step_status_json or {}
    status[payload.current_step] = 'completed'
    case.state = payload.state
    case.current_step = payload.current_step
    case.step_status_json = status
    case.updated_at = datetime.utcnow()
    db.merge(case)
    db.merge(MetricEvent(
        id=f'evt-onb-step-{case_id}-{payload.current_step}',
        event_name='onboarding.step.completed',
        lead_id=case.lead_id,
        props_json={'state': payload.state, 'step': payload.current_step},
    ))
    db.commit()
    return {'case_id': case_id, 'state': payload.state, 'current_step': payload.current_step}


@router.get('/{case_id}/faq')
def onboarding_faq(case_id: str, q: str, locale: str = 'en', db: Session = Depends(get_db)):
    case = db.get(OnboardingCase, case_id)
    if not case:
        raise HTTPException(status_code=404, detail='Onboarding case not found')

    rag = answer_faq(question=q, locale=locale)
    return {'answer': rag.answer, 'citations': rag.citations}
