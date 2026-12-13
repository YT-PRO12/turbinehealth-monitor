"""Threshold units are part of the sensor interpretation contract."""
import pytest

from turbinehealth.monitor import DEFAULT_THRESHOLDS, Threshold


def test_default_thresholds_have_nonempty_units():
    assert all(rule.unit.strip() for rule in DEFAULT_THRESHOLDS.values())


@pytest.mark.parametrize("unit", ["", "   ", None, 1, False])
def test_threshold_rejects_missing_or_non_string_unit(unit):
    with pytest.raises(ValueError, match="unit"):
        Threshold(unit, 0, 1, 2, 3, 4, 5)


def test_threshold_preserves_valid_unit_text():
    rule = Threshold("°C", -10, -5, 0, 80, 90, 100)
    assert rule.unit == "°C"
