# Market Event Analyzer

AI-assisted analysis of news events and their potential market impact.

## Goal
To build a modular pipeline that collects news and generates structured market impact analysis.

## Current Status

Implemented:
- RSS news fetching
- Source validation
- Multi-source aggregation
- Text cleaning and normalization
- Deduplication
- Last-24-hour filtering
- Timestamp-based sorting
- Raw JSON snapshot saving

Current data sources:
- MarketWatch
- Bloomberg Markets

## Project Structure

```text
market-event-analyzer/
│
├── config/
│   ├── settings.py        # configuration parameters
│   └── prompts.py         # LLM prompts used for analysis
│
├── data/
│   ├── raw/               # collected news data
│   └── outputs/           # processed outputs (CSV/Excel reports)
│
├── src/
│   ├── __init__.py
│   ├── news_fetcher.py    # collects news from sources
│   ├── analyzer.py        # LLM-based market impact analysis
│   └── writer.py          # writes structured results to files
│
├── main.py                # pipeline entry point
├── requirements.txt       # project dependencies
├── .gitignore             # files ignored by git
└── README.md
```
