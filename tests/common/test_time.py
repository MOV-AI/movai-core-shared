"""Unit tests for common/time.py."""

from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import pytest

from movai_core_shared.common import time


@pytest.fixture
def frozen_clock():
    fixed_time = datetime(2024, 6, 1, 21, tzinfo=timezone.utc)
    with patch.object(time, "datetime") as mock_datetime:
        mock_datetime.now.side_effect = lambda tz: fixed_time.astimezone(tz)
        yield


def test_get_current_time_without_passing_timezone(frozen_clock):
    assert time.get_current_time_with_timezone() == "2024-06-01T21:00:00+00:00"


def test_get_current_time_with_non_default_timezone(frozen_clock):
    utc_plus_five = timezone(timedelta(hours=5))
    assert (
        time.get_current_time_with_timezone(timezone=utc_plus_five) == "2024-06-02T02:00:00+05:00"
    )


def test_get_current_time_string_without_passing_timezone(frozen_clock):
    assert time.get_current_time_string_with_timezone() == "01/06/2024 at 21:00:00"


def test_get_current_time_string_with_non_default_timezone(frozen_clock):
    utc_plus_five = timezone(timedelta(hours=5))
    assert (
        time.get_current_time_string_with_timezone(timezone=utc_plus_five)
        == "02/06/2024 at 02:00:00"
    )
