import pandas as pd
import pytest


@pytest.fixture
def row():
    return pd.DataFrame([{
        "timestamp": "2026-09-01T00:00:00Z",
        "turbine_id": "WT-001",
        "wind_speed_mps": 10.0,
        "rotor_speed_rpm": 15.0,
        "generator_temp_c": 75.0,
        "gearbox_temp_c": 80.0,
        "oil_temp_c": 70.0,
        "vibration_mm_s": 2.0,
        "power_output_kw": 1800.0,
        "blade_pitch_deg": 4.0,
        "generator_rpm": 1500.0,
    }])
