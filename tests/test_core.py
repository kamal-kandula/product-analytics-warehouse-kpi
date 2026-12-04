import pytest

from product_analytics_warehouse_kpi import core


def test_user_level_conversion_rate_is_deduplicated():
    records = [
        {"user_id": "u1", "session_id": "s1", "event_name": "view"},
        {"user_id": "u1", "session_id": "s1", "event_name": "purchase", "revenue": 20},
        {"user_id": "u1", "session_id": "s2", "event_name": "purchase", "revenue": 5},
        {"user_id": "u2", "session_id": "s3", "event_name": "view"},
    ]
    result = core.analyze(records)
    assert result["active_users"] == 2
    assert result["sessions"] == 3
    assert result["converted_users"] == 1
    assert result["conversion_rate"] == 0.5
    assert result["revenue"] == 25.0


@pytest.mark.parametrize("revenue", [-1, float("nan"), float("inf"), "bad"])
def test_invalid_revenue_is_rejected(revenue):
    assert core.validate_records([{"event_name": "purchase", "revenue": revenue}])


def test_non_object_rows_are_rejected():
    assert core.validate_records([None]) == ["record[0] must be an object"]


def test_empty_input_has_zero_rates():
    result = core.analyze([])
    assert result["active_users"] == 0
    assert result["conversion_rate"] == 0.0
