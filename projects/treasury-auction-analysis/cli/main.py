from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from treasury_auction_analysis.analytics import build_auction_report
from treasury_auction_analysis.io import read_auctions, write_report

app = typer.Typer(add_completion=False)

@app.command("analyze")
def analyze_command(
    input: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
) -> None:
    auctions = read_auctions(str(input))
    report = build_auction_report(auctions)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_report(report, str(output))
    print(f"[green]Auction report written to {output}[/green]")

if __name__ == "__main__":
    app()
