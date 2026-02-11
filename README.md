# Automated Outreach & Enrollment Agents (MVP)

This repository contains a runnable MVP scaffold for AI-assisted outreach and enrollment.

## Tech Stack
- Backend: FastAPI + SQLAlchemy + Alembic + Celery
- DB: SQLite default (switchable to Postgres)
- Queue: Redis
- Frontend: React + Vite
- Integrations: Mock + production adapters (Twilio/Meta/SMTP/Voice)

## Quick Start
1. Start Redis
   - `docker compose up -d`
2. Backend setup
   - `cd backend`
   - `python -m venv .venv`
   - `.venv\Scripts\activate`
   - `pip install -r requirements.txt`
   - `copy .env.example .env`
   - `alembic upgrade head`
   - `python scripts/seed_data.py`
   - `uvicorn app.main:app --reload`
3. Optional worker
   - `celery -A app.workers.celery_app.celery worker -l info`
4. Frontend setup
   - `cd frontend`
   - `npm install`
   - `npm run dev`

## Demo Flow
- Dashboard button: `Run Demo Flow`
- or script: `powershell -ExecutionPolicy Bypass -File scripts/demo.ps1`

## Provider Setup
- Keep defaults for local mock sends:
  - `SMS_PROVIDER=mock`
  - `WHATSAPP_PROVIDER=mock`
  - `EMAIL_PROVIDER=mock`
  - `VOICE_PROVIDER=mock`
- Production examples:
  - `SMS_PROVIDER=twilio`
  - `WHATSAPP_PROVIDER=meta`
  - `EMAIL_PROVIDER=smtp`
  - `VOICE_PROVIDER=twilio`
- Configure required credentials in `backend/.env`.

## Included Compliance Controls
- Per-channel consent checks
- Opt-out blocking
- Campaign approval gate
- Event/audit scaffolding for traceability

## Next
- Add contact vault for real phone/email PII handling
- Add fairness metrics and model monitoring jobs
- Replace RAG stub with indexed multilingual KB
