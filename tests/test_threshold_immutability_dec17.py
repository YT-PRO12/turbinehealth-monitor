from dataclasses import FrozenInstanceError
import pytest

from turbinehealth.monitor import HealthMonitor, Threshold, DEFAULT_THRESHOLDS


def test_threshold_objects_are_immutable():
    threshold = DEFAULT_THRESHOLDS["generator_temp_c"]
    with pytest.raises(FrozenInstanceError):
        threshold.healthy_max = 70


def test_monitor_copies_threshold_mapping_on_construction():
    supplied = dict(DEFAULT_THRESHOLDS)
    monitor = HealthMonitor(supplied)
    supplied.clear()
    assert set(monitor.thresholds) == set(DEFAULT_THRESHOLDS)


def test_threshold_rejects_blank_units_and_nonfinite_limits():
    with pytest.raises(ValueError, match="unit"):
        Threshold(" ", 0, 0, 0, 10, 20, 30)
    with pytest.raises(ValueError, match="finite numbers"):
        Threshold("C", 0, 0, 0, 10, float("inf"), 30)