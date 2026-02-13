from app.config import get_settings


def test_settings():
    settings = get_settings()
    assert settings.app_name == "FastDataProcessor"
    assert settings.retry_count == 3
