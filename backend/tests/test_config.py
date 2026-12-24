import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_default_is_mock_mode():
    assert Settings(_env_file=None).llm_mode == "mock"


def test_round_limit_is_validated():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, max_negotiation_rounds=0)


def test_cors_origins_are_split():
    s = Settings(_env_file=None, cors_origins="http://a.com, http://b.com")
    assert s.cors_origin_list == ["http://a.com", "http://b.com"]