from app.db import models


def heuristic_score(lead: models.YouthProfile) -> tuple[float, list[str], str]:
    reasons: list[str] = []
    score = 0.35

    if lead.digital_literacy_level in {'high', 'medium'}:
        score += 0.15
        reasons.append('Digital readiness is sufficient for mobile onboarding')

    if lead.consent_whatsapp or lead.consent_sms:
        score += 0.2
        reasons.append('Direct consented communication channel available')

    if lead.age_band in {'18-21', '22-25'}:
        score += 0.2
        reasons.append('Age band aligns with core program eligibility')

    if lead.preferred_language != 'en':
        score += 0.05
        reasons.append('Localized communication can be used')

    score = min(max(score, 0.0), 0.99)
    action = 'send_whatsapp_then_sms_48h_followup' if lead.consent_whatsapp else 'send_sms_then_call_task_48h'
    return score, reasons or ['Baseline heuristic score'], action
