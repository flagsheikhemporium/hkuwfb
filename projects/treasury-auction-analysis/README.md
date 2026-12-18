# Treasury Auction Analysis

Fixed-income analytics project for studying U.S. Treasury auction demand, bid-to-cover behavior, and tail risk indicators.

## MVP Features
- Auction demand trend metrics by tenor
- Bid-to-cover summary and rolling averages
- Tail proxy analysis (auction stop-out vs when-issued)
- CLI workflow + sample data + tests + notebook

## Quickstart
1. `poetry install`
2. `poetry run auctiontool analyze --input data/sample/auctions.csv --output outputs/auction_report.csv`

## Personal Goal
Showcase event-driven rates analytics and data automation in a recruiter-facing project.
