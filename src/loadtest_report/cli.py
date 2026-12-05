import typer

app = typer.Typer()

@app.command()
def report(file: str):
    """
    Generate a report from the given load test result file.
    """

    with open(file, "r") as f:
        data = f.read()

    print("File content:")
    print(data)

if __name__ == "__main__":
    app()