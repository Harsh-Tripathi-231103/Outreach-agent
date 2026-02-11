from pydantic import BaseModel


class LeadCreate(BaseModel):
    id: str
    first_name: str | None = None
    age_band: str
    district_code: str
    preferred_language: str = 'en'
    digital_literacy_level: str = 'medium'
    consent_sms: bool = False
    consent_whatsapp: bool = False
    consent_email: bool = False
    consent_voice: bool = False


class LeadScoreResponse(BaseModel):
    lead_id: str
    propensity_score: float
    recommended_next_action: str
    rationale: list[str]
    model_version: str
