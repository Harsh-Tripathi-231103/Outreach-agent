from datetime import datetime, timedelta

from app.db.models import Geography, MessageTemplate, ProgramCatalog
from app.db.session import SessionLocal


def seed() -> None:
    db = SessionLocal()
    try:
        geographies = [
            Geography(id=1, state_code='MH', state_name='Maharashtra', district_code='D001', district_name='Pune', rural_ratio=0.35),
            Geography(id=2, state_code='UP', state_name='Uttar Pradesh', district_code='D010', district_name='Lucknow', rural_ratio=0.48),
        ]
        programs = [
            ProgramCatalog(
                id='P101',
                program_name='SkillTrack',
                state_code='MH',
                min_age=18,
                max_age=29,
                required_education_level='class_10',
                requires_docs=True,
                deadline=datetime.utcnow() + timedelta(days=45),
                active=True,
            ),
            ProgramCatalog(
                id='P102',
                program_name='JobReady',
                state_code='UP',
                min_age=18,
                max_age=27,
                required_education_level='class_12',
                requires_docs=False,
                deadline=datetime.utcnow() + timedelta(days=60),
                active=True,
            ),
        ]
        templates = [
            MessageTemplate(
                id='wa_short_v1',
                channel='whatsapp',
                language='en',
                locale='default',
                tone='supportive',
                content='Hi {{name}}, training seats for {{program}} in {{district}} are open. Check eligibility: {{cta_link}}',
                content_type='text',
                safety_flags_json={'contains_optout': True},
                version=1,
            ),
            MessageTemplate(
                id='sms_short_v1',
                channel='sms',
                language='en',
                locale='default',
                tone='supportive',
                content='{{name}}, {{program}} enrollment open in {{district}}. Start: {{cta_link}} Reply STOP to opt out.',
                content_type='text',
                safety_flags_json={'contains_optout': True},
                version=1,
            ),
        ]

        for row in geographies + programs + templates:
            db.merge(row)

        db.commit()
        print('Seed data inserted/updated.')
    finally:
        db.close()


if __name__ == '__main__':
    seed()
