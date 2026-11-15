"""A single anomalous sensor should not contaminate other readings."""
import pandas as pd

from turbinehealth.monitor import HealthMonitor


def test_anomalous_generator_is_reported_without_changing_other_sensors():
    source = pd.DataFrame([{
        "timestamp": "2026-11-15T08:00:00Z",
        "turbine_id": "WT-SYNTHETIC",
        "wind_speed_mps": 10.0,
        "rotor_speed_rpm": 15.0,
        "generator_temp_c": 110.0,
        "gearbox_temp_c": 80.0,
        "oil_temp_c": 70.0,
        "vibration_mm_s": 2.0,
        "power_output_kw": 1800.0,
        "blade_pitch_deg": 4.0,
        "generator_rpm": 1500.0,
    }])
    original = source.copy(deep=True)
    result = HealthMonitor().evaluate(source).iloc[0]

    assert result["health"] == "CRITICAL"
    assert result["generator_temp_c_status"] == "CRITICAL"
    assert result["gearbox_temp_c_status"] == "HEALTHY"
    assert result["wind_speed_mps_status"] == "HEALTHY"
    assert "generator_temp_c" in result["reasons"]
    assert "gearbox_temp_c:" not in result["reasons"]
    pd.testing.assert_frame_equal(source, original)
