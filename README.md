# Market Event Analyzer

AI-powered pipeline that converts financial news into structured, machine-readable market signals.

## Goal
To build a modular pipeline that collects news and generates structured market impact analysis.

## Current Status

**V1 complete**

## Key Features
- Multi-source RSS ingestion (MarketWatch, Bloomberg)
- Data cleaning, normalization, and deduplication
- LLM-based structured market event analysis
- Retry logic for more robust API interaction
- JSON output for structured storage
- CSV export for analysis and visualization
- Modular and extensible architecture

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/kangcheng-lin/market-event-analyzer.git
cd market-event-analyzer
```

### 2. Create environment

```bash
conda create -n market-env python=3.10
conda activate market-env
pip install -r requirements.txt
```

### 3. Set up API Key

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

### 4. Run the pipeline

```bash
python main.py
```

### Example Output

#### JSON (Structured Analysis)

```json
{
  "date": "2026-03-18 17:19:00",
  "headline": "Treasury market flashes sign of growing stagflation risks",
  "source": "MarketWatch",
  "summary": "A worrisome trading pattern in the roughly $30 trillion Treasury market points to concerns about the economy and inflation.",
  "event_type": "macroeconomic",
  "region": "United States",
  "affected_sectors": ["financials", "consumer discretionary", "utilities", "industrials"],
  "affected_assets": ["U.S. Treasuries", "equities", "commodities", "gold"],
  "market_direction": "mixed",
  "short_term_impact": "Bearish pressure on equities and Treasury yields may rise due to inflation concerns; gold and commodities could rally as inflation hedges.",
  "medium_term_impact": "Potentially prolonged economic stagnation combined with persistent inflation could weigh on cyclical stocks and prompt cautious monetary policy expectations, keeping bond market volatility elevated.",
  "is_priced_in": "uncertain",
  "priced_in_reason": "The mention of a 'worrisome trading pattern' indicates growing market attention but does not confirm full pricing in of stagflation risk, especially given the complexity and uncertainty of stagflation outcomes.",
  "confidence": "medium",
  "reasoning": "Signs from the Treasury market suggest investors are increasingly worried about stagflation, which typically causes a difficult environment of slow growth and rising prices. This combination tends to pressure equities negatively while pushing yields up due to inflation fears, although central bank responses may limit yield spikes. Commodities and gold often benefit as inflation hedges. The exact degree to which these concerns are priced in is unclear, leading to mixed market reactions.",
  "key_risks": [
    "Potential for central banks to misjudge inflation vs growth trade-offs",
    "Unexpected shocks worsening economic stagnation or inflation",
    "Market volatility driven by changing macroeconomic data"
  ],
  "what_to_watch": [
    "Federal Reserve policy signals and inflation data",
    "Treasury yield curve movements and spreads",
    "Equity sector performance, especially consumer discretionary and utilities"
  ]
}
```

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
