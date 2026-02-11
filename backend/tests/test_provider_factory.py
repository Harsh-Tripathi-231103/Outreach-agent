from app.integrations.mock_provider import MockProvider
from app.integrations.provider_factory import get_provider


def test_default_sms_provider_is_mock():
    provider = get_provider('sms')
    assert isinstance(provider, MockProvider)
