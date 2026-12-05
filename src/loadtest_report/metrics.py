import pandas as pd

def _summarize(group: pd.DataFrame, duration_s: float) -> dict:
    """
    Summarize the metrics for a given group of data.
    """
    elapsed = group["elapsed"]
    return {
        "count": len(elapsed),
        "avg": elapsed.mean(),
        "min": elapsed.min(),
        "max": elapsed.max(),
        "p95": elapsed.quantile(0.95),
        "p99": elapsed.quantile(0.99),
        "error_rate": (~group["success"]).mean() * 100,
        "throughput": len(group) / duration_s if duration_s > 0 else 0.0,
    }

def calculate_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate metrics from the JMeter DataFrame.
    """
    duration_s = (df["timeStamp"].max() - df["timeStamp"].min()).total_seconds()

    rows = {label: _summarize(group, duration_s) for label, group in df.groupby("label")}
    rows["TOTAL"] = _summarize(df, duration_s)

    return pd.DataFrame.from_dict(rows, orient="index").round(2)