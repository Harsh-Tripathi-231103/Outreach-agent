TEMPLATES = {
    'whatsapp_short': 'Hi {{name}}, training seats for {{program}} in {{district}} are open. Check eligibility: {{cta_link}}',
    'sms_short': '{{name}}, {{program}} enrollment open in {{district}}. Start: {{cta_link}} Reply STOP to opt out.',
    'email_subject': '{{name}}, you may be eligible for {{program}}',
    'email_body': 'Hello {{name}}, opportunities in {{district}} are open. Register here: {{cta_link}}. Deadline: {{deadline}}.',
    'voice_script': 'Hello {{name}}, this is support for {{program}} in {{district}}. Press 1 to continue.',
}


def render_template(template_key: str, values: dict[str, str]) -> str:
    template = TEMPLATES.get(template_key, '')
    for k, v in values.items():
        template = template.replace('{{' + k + '}}', str(v))
    return template
