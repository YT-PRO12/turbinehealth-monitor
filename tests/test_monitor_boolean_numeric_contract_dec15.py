"""Booleans must never be silently treated as numeric sensor measurements."""
import numpy as np
import pytest
from turbinehealth.monitor import HealthMonitor

@pytest.mark.parametrize("value",[True,False,np.bool_(True),np.bool_(False)])
@pytest.mark.parametrize("sensor",["wind_speed_mps","rotor_speed_rpm","generator_temp_c","vibration_mm_s"])
def test_boolean_sensor_value_is_classified_as_critical(row,sensor,value):
    row.loc[0,sensor]=value
    result=HealthMonitor().evaluate(row)
    assert result.health.iloc[0]=="CRITICAL"
    assert "missing or non-finite" in result.reasons.iloc[0]

def test_numeric_text_remains_parseable_for_sensor_import(row):
    row.loc[0,"generator_temp_c"]="75.5"
    result=HealthMonitor().evaluate(row)
    assert result.health.iloc[0]=="HEALTHY"
    assert result.generator_temp_c.iloc[0]==75.5