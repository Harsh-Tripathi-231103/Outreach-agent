$base = "http://localhost:8000"

Invoke-RestMethod -Method Post -Uri "$base/leads" -ContentType "application/json" -Body (@{
  id = "L2001"
  first_name = "Ravi"
  age_band = "22-25"
  district_code = "D010"
  preferred_language = "hi"
  digital_literacy_level = "medium"
  consent_sms = $true
  consent_whatsapp = $true
} | ConvertTo-Json)

Invoke-RestMethod -Method Post -Uri "$base/leads/L2001/score"

Invoke-RestMethod -Method Post -Uri "$base/campaigns" -ContentType "application/json" -Body (@{
  id = "C2001"
  name = "Demo Outreach"
  goal = "onboarding_start"
  segment_filter = @{ district_code = @("D010") }
} | ConvertTo-Json -Depth 5)

Invoke-RestMethod -Method Post -Uri "$base/campaigns/C2001/approve" -ContentType "application/json" -Body (@{
  approved_by = "admin_demo"
} | ConvertTo-Json)

Invoke-RestMethod -Method Post -Uri "$base/messages/send" -ContentType "application/json" -Body (@{
  campaign_id = "C2001"
  lead_id = "L2001"
  channel = "whatsapp"
  template_key = "whatsapp_short"
  values = @{
    name = "Ravi"
    district = "D010"
    program = "SkillTrack"
    cta_link = "https://example.org/apply"
  }
} | ConvertTo-Json -Depth 8)

Invoke-RestMethod -Method Post -Uri "$base/onboarding/start" -ContentType "application/json" -Body (@{
  lead_id = "L2001"
  program_id = "P101"
} | ConvertTo-Json)

Invoke-RestMethod -Method Get -Uri "$base/analytics/kpis"
