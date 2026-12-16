import pandas as pd
from turbinehealth.monitor import HealthMonitor, latest_health


def test_distinct_turbines_can_report_at_the_same_utc_instant(row):
    second = row.copy()
    second.loc[0, "turbine_id"] = "WT-002"
    second.loc[0, "generator_temp_c"] = 110.0
    combined = pd.concat([row, second], ignore_index=True)

    evaluated = HealthMonitor().evaluate(combined)
    latest = latest_health(evaluated)

    assert len(latest) == 2
    assert set(latest.turbine_id) == {"WT-001", "WT-002"}
    states = dict(zip(latest.turbine_id, latest.health))
    assert states == {"WT-001": "HEALTHY", "WT-002": "CRITICAL"}