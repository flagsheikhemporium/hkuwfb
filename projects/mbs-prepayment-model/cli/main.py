# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from mbs_prepayment_model.io import read_pool_history, write_projection
from mbs_prepayment_model.model import project_cpr_scenarios

app = typer.Typer(add_completion=False)

@app.command("run")
def run_command(
    input: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    history = read_pool_history(str(input))
    projection = project_cpr_scenarios(history)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_projection(projection, str(output))
    print(f"[green]Prepayment projection written to {output}[/green]")

if __name__ == "__main__":
    app()
