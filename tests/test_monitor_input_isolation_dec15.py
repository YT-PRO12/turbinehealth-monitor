"""Sensor evaluation should not rewrite the uploaded history frame."""
import pandas as pd
from turbinehealth.monitor import HealthMonitor

def test_evaluation_preserves_original_dtypes_and_values():
    frame=pd.DataFrame([{"timestamp":"2026-12-15T10:00:00+05:30","turbine_id":" WT-01 ",
        "wind_speed_mps":10,"rotor_speed_rpm":15,"generator_temp_c":75,
        "gearbox_temp_c":80,"oil_temp_c":70,"vibration_mm_s":2,
        "power_output_kw":1800,"blade_pitch_deg":4,"generator_rpm":1500}])
    before=frame.copy(deep=True)
    result=HealthMonitor().evaluate(frame)
    assert result.health.iloc[0]=="HEALTHY"
    pd.testing.assert_frame_equal(frame,before)

def test_normalized_turbine_identifier_is_confined_to_result(row):
    row.loc[0,"turbine_id"]="  WT-ALPHA  "
    result=HealthMonitor().evaluate(row)
    assert result.turbine_id.iloc[0]=="WT-ALPHA"
    assert row.turbine_id.iloc[0]=="  WT-ALPHA  "