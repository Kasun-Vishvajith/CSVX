from typer.testing import CliRunner
from csvx.cli.main import app

runner = CliRunner()


def test_profile_stub() -> None:
    result = runner.invoke(app, ["profile", "dummy.csv"])
    assert result.exit_code == 0
    assert "profiler not yet connected" in result.stdout
