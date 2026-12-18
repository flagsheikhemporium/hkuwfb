# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from credit_spread_dashboard.analytics import build_spread_report
from credit_spread_dashboard.io import read_csv, write_csv

app = typer.Typer(add_completion=False)

@app.command("analyze")
def analyze_command(
    spreads: Path = typer.Option(..., exists=True),
    benchmark: Path = typer.Option(..., exists=True),
    alerts: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    spreads_df = read_csv(str(spreads))
    benchmark_df = read_csv(str(benchmark))
    alerts_df = read_csv(str(alerts))
    report = build_spread_report(spreads_df, benchmark_df, alerts_df)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_csv(report, str(output))
    print(f"[green]Spread analytics report written to {output}[/green]")

if __name__ == "__main__":
    app()
