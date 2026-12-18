from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from fixed_income_immunization.io import read_assets, read_liabilities, write_plan
from fixed_income_immunization.optimizer import build_immunization_plan

app = typer.Typer(add_completion=False)

@app.command("optimize")
def optimize_command(
    assets: Path = typer.Option(..., exists=True),
    liabilities: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    asset_df = read_assets(str(assets))
    liability_df = read_liabilities(str(liabilities))
    plan = build_immunization_plan(asset_df, liability_df)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_plan(plan, str(output))
    print(f"[green]Immunization plan written to {output}[/green]")

if __name__ == "__main__":
    app()
