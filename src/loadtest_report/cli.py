import typer

app = typer.Typer()

@app.command()
def report(file: str):
    """
    Generate a report from the given load test result file.
    """
    print(f"Generating report from {file}...")

if __name__ == "__main__":
    app()