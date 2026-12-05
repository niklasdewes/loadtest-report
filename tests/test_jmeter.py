from pathlib import Path
import pytest
from loadtest_report.parsers.jmeter import load_jmeter_csv

def test_load_run1():
    df = load_jmeter_csv(Path("tests/data/jmeter_run1.csv"))
    assert not df.empty
    assert set(df["label"]) == {
        "01 GET /api/products",
        "02 GET /api/search",
        "03 POST /api/checkout",
    }

def test_invalid_csv(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("foo,bar\n1,2\n")
    with pytest.raises(ValueError, match="Missing required columns"):
        load_jmeter_csv(bad)