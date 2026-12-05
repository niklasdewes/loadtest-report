from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"timeStamp", "elapsed", "label", "responseCode", "success"}

def load_jmeter_csv(file_path: Path) -> pd.DataFrame:
    """
    Load a JMeter CSV file into a pandas DataFrame.
    """
    df = pd.read_csv(file_path)

    # Check if all required columns are present
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns in JMeter CSV: {missing_columns}")

    df["timeStamp"] = pd.to_datetime(df["timeStamp"], unit="ms")
    df["success"] = df["success"].astype(str).str.lower().map({"true": True, "false": False})

    return df[["timeStamp", "elapsed", "label", "responseCode", "success"]]