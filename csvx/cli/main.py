import typer
from rich.console import Console

app = typer.Typer(
    name="csvx",
    help="CSVX: A modern CLI tool for CSV profiling and analysis.",
    no_args_is_help=True,
)
console = Console()


@app.callback()
def callback() -> None:
    """
    CSVX: A modern CLI tool for CSV profiling and analysis.
    """
    pass


@app.command()
def profile(
    file: str = typer.Argument(..., help="Path to the CSV file to analyze")
) -> None:
    """
    Profile the structural properties of a CSV file.
    """
    console.print("[bold yellow]profiler not yet connected[/bold yellow]")


if __name__ == "__main__":
    app()
