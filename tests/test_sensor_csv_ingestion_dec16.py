import io
import pytest
from turbinehealth.monitor import load_csv


def test_empty_csv_is_rejected_with_a_clear_domain_error():
    with pytest.raises(ValueError, match="readable UTF-8 table"):
        load_csv(io.StringIO(""))


def test_malformed_csv_is_rejected_instead_of_returning_partial_records():
    malformed = io.StringIO('timestamp,turbine_id,reading\n2026-12-16,WT-1,1\n2026-12-17,WT-2,2,extra\n')
    with pytest.raises(ValueError, match="readable UTF-8 table"):
        load_csv(malformed)


def test_header_only_file_is_parsed_as_a_table_for_schema_validation():
    frame = load_csv(io.StringIO("timestamp,turbine_id,wind_speed_mps\n"))
    assert frame.empty
    assert frame.columns.tolist() == ["timestamp", "turbine_id", "wind_speed_mps"]