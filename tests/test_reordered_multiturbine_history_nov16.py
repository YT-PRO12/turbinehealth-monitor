"""Independent turbines retain historical anomaly records in any input order."""
import pandas as pd

from turbinehealth.monitor import HealthMonitor, latest_health, recent_alerts


def row(time, turbine, temperature):
    return {
        "timestamp": time, "turbine_id": turbine,
        "wind_speed_mps": 10.0, "rotor_speed_rpm": 15.0,
        "generator_temp_c": temperature, "gearbox_temp_c": 80.0,
        "oil_temp_c": 70.0, "vibration_mm_s": 2.0,
        "power_output_kw": 1800.0, "blade_pitch_deg": 4.0,
        "generator_rpm": 1500.0,
    }


def test_interleaved_rows_preserve_alerts_and_independent_latest_state():
    input_rows = pd.DataFrame([
        row("2026-11-16T10:10:00Z", "WT-A", 75),
        row("2026-11-16T10:05:00Z", "WT-B", 110),
        row("2026-11-16T10:00:00Z", "WT-A", 90),
    ])
    evaluated = HealthMonitor().evaluate(input_rows)
    latest = latest_health(evaluated).set_index("turbine_id")
    alerts = recent_alerts(evaluated)

    assert latest.loc["WT-A", "health"] == "HEALTHY"
    assert latest.loc["WT-B", "health"] == "CRITICAL"
    assert len(alerts) == 2
    assert alerts["health"].tolist() == ["CRITICAL", "WARNING"]
    assert set(alerts["turbine_id"]) == {"WT-A", "WT-B"}
    assert list(evaluated["timestamp"]) == sorted(evaluated["timestamp"])
