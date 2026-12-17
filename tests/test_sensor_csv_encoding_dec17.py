import io
import pandas as pd
import pytest

from turbinehealth.monitor import HealthMonitor, load_csv


def test_csv_reader_rejects_non_utf8_bytes():
    with pytest.raises(ValueError, match="readable UTF-8"):
        load_csv(io.BytesIO(b"timestamp,turbine_id\n\xff,WT-01\n"))


def test_health_monitor_rejects_header_only_history():
    frame = pd.DataFrame(columns=[
        "timestamp", "turbine_id", "wind_speed_mps", "rotor_speed_rpm",
        "generator_temp_c", "gearbox_temp_c", "oil_temp_c", "vibration_mm_s",
        "power_output_kw", "blade_pitch_deg", "generator_rpm",
    ])
    with pytest.raises(ValueError, match="between 1 and 20,000"):
        HealthMonitor().evaluate(frame)