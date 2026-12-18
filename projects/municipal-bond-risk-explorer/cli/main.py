# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from municipal_bond_risk.analytics import build_muni_risk_report
from municipal_bond_risk.io import read_muni, read_treasury, write_report

app = typer.Typer(add_completion=False)

@app.command("analyze")
def analyze_command(
    muni: Path = typer.Option(..., exists=True),
    treasury: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
    tax_rate: float = typer.Option(0.35),
) -> None:
    muni_df = read_muni(str(muni))
    treasury_df = read_treasury(str(treasury))
    report = build_muni_risk_report(muni_df, treasury_df, tax_rate=tax_rate)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_report(report, str(output))
    print(f"[green]Muni risk report written to {output}[/green]")

if __name__ == "__main__":
    app()
