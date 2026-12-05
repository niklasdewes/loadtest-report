import pandas as pd
from loadtest_report.metrics import calculate_metrics

def make_df():
    return pd.DataFrame({
        "timeStamp": pd.to_datetime([0, 1000, 2000, 3000], unit="ms"),
        "label": ["A", "A", "B", "B"],
        "elapsed": [100, 200, 300, 400],
        "responseCode": ["200", "200", "500", "200"],
        "success": [True, True, False, True]
    })

def test_avg_per_label():
    m = calculate_metrics(make_df())
    assert m.loc["A", "avg"] == 150.0
    assert m.loc["B", "avg"] == 350.0

def test_error_rate():
    m = calculate_metrics(make_df())
    assert m.loc["A", "error_rate"] == 0
    assert m.loc["B", "error_rate"] == 50
    assert m.loc["TOTAL", "error_rate"] == 25

def test_total_count():
    m = calculate_metrics(make_df())
    assert m.loc["TOTAL", "count"] == 4