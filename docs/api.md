# API Endpoints

## Leads
- POST `/leads`
- POST `/leads/{lead_id}/score`

## Campaigns
- POST `/campaigns`
- POST `/campaigns/{campaign_id}/plan`
- POST `/campaigns/{campaign_id}/approve`

## Messages
- POST `/messages/send`

## Onboarding
- POST `/onboarding/start`
- POST `/onboarding/{case_id}/step`
- GET `/onboarding/{case_id}/faq?q=...`

## Analytics
- GET `/analytics/kpis`
- GET `/analytics/events`

## Migrations / Seed
- `alembic upgrade head`
- `python scripts/seed_data.py`
