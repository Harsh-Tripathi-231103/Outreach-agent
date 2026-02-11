from datetime import datetime


def build_campaign_plan(campaign_id: str, segment_filter: dict) -> dict:
    return {
        'campaign_id': campaign_id,
        'generated_at': datetime.utcnow().isoformat(),
        'segment_filter': segment_filter,
        'channels': [
            {'type': 'whatsapp', 'allocation_pct': 60},
            {'type': 'sms', 'allocation_pct': 30},
            {'type': 'voice_task', 'allocation_pct': 10},
        ],
        'cadence': {
            'max_touches_per_7d': 3,
            'steps': [
                {'day_offset': 0, 'channel': 'whatsapp', 'template_id': 'wa_short_v1'},
                {'day_offset': 2, 'channel': 'sms', 'template_id': 'sms_short_v1'},
                {'day_offset': 4, 'channel': 'voice_task', 'template_id': 'voice_v1'},
            ],
        },
        'ab_test': {
            'experiment_key': 'copy_tone_test',
            'variants': ['A', 'B'],
            'split_pct': [50, 50],
        },
        'compliance': {
            'require_consent': True,
            'opt_out_keyword': 'STOP',
            'quiet_hours_local': {'start': '21:00', 'end': '08:00'},
        },
    }
