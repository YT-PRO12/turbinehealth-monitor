"""An improving turbine must not erase its previous warning history."""
import pandas as pd

from turbinehealth.monitor import HealthMonitor, latest_health, recent_alerts


def reading(when, temperature):
    return {
        "timestamp": when, "turbine_id": "WT-SYNTH",
        "wind_speed_mps": 10.0, "rotor_speed_rpm": 15.0,
        "generator_temp_c": temperature, "gearbox_temp_c": 80.0,
        "oil_temp_c": 70.0, "vibration_mm_s": 2.0,
        "power_output_kw": 1800.0, "blade_pitch_deg": 4.0,
        "generator_rpm": 1500.0,
    }


def test_recent_alert_retained_after_healthy_reading():
    data = pd.DataFrame([
        reading("2026-11-17T10:05:00Z", 75),
        reading("2026-11-17T10:00:00Z", 90),
    ])
    evaluated = HealthMonitor().evaluate(data)
    latest = latest_health(evaluated)
    assert latest.iloc[0]["health"] == "HEALTHY"
    alerts = recent_alerts(evaluated)
    assert alerts["health"].tolist() == ["WARNING"]
    assert alerts["turbine_id"].tolist() == ["WT-SYNTH"]


def test_no_alerts_for_healthy_history():
    evaluated = HealthMonitor().evaluate(
        pd.DataFrame([reading("2026-11-17T10:00:00Z", 75)])
    )
    assert recent_alerts(evaluated).empty
