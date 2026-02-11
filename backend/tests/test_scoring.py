from app.services.localization import render_template


def test_render_template():
    out = render_template('sms_short', {'name': 'Asha', 'program': 'SkillTrack', 'district': 'Pune', 'cta_link': 'https://x'})
    assert 'Asha' in out
    assert 'SkillTrack' in out
