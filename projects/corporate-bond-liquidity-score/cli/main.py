# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from corporate_bond_liquidity.analytics import build_liquidity_scores
from corporate_bond_liquidity.io import read_bonds, write_scores

app = typer.Typer(add_completion=False)

@app.command("score")
def score_command(
    input: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    bonds = read_bonds(str(input))
    report = build_liquidity_scores(bonds)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_scores(report, str(output))
    print(f"[green]Liquidity score report written to {output}[/green]")

if __name__ == "__main__":
    app()
