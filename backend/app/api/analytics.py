from collections import Counter

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import MetricEvent
from app.db.session import get_db

router = APIRouter()


@router.get('/kpis')
def get_kpis(db: Session = Depends(get_db)):
    events = db.execute(select(MetricEvent.event_name)).all()
    counts = Counter([row[0] for row in events])
    sent = counts.get('campaign.message.sent', 0)
    replied = counts.get('campaign.message.replied', 0)
    enrolled = counts.get('onboarding.enrolled', 0)
    return {
        'reach': sent,
        'reply_rate': round(replied / sent, 4) if sent else 0,
        'enrollment_rate': round(enrolled / sent, 4) if sent else 0,
        'event_counts': dict(counts),
    }


@router.get('/events')
def list_events(limit: int = 100, db: Session = Depends(get_db)):
    rows = db.execute(select(MetricEvent).limit(limit)).scalars().all()
    return [
        {
            'id': r.id,
            'event_name': r.event_name,
            'lead_id': r.lead_id,
            'campaign_id': r.campaign_id,
            'channel': r.channel,
            'props': r.props_json,
            'ts': r.ts.isoformat(),
        }
        for r in rows
    ]
