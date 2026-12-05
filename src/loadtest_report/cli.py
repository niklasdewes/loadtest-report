from pathlib import Path

import typer

from loadtest_report.metrics import calculate_metrics
from loadtest_report.parsers.jmeter import load_jmeter_csv

app = typer.Typer()

@app.command()
def report(file: str):
    """
    Generate a report from the given load test result file.
    """
    df = load_jmeter_csv(Path(file))
    print(calculate_metrics(df).to_string())

if __name__ == "__main__":
    app()