# MScFE 690 Capstone - Module 3 Analyze Repository

## Project Title
Risk Mitigation for Short-Term Mean-Reversion Systems

## Group Members
- Elias Wetterstein Roennow
- Paul Mukara
- Hoe Tung Chen

## Purpose of this repository
This repository supports the Module 3 Analyze submission. It shows that the group has started to develop the code structure for the capstone project rather than only describing the intended methodology in writing.

The final research question is:

> Can explicit risk-mitigation rules improve the out-of-sample risk-adjusted performance of short-term mean-reversion strategies across liquid financial instruments after transaction costs and slippage are included?

## Repository contents

```text
notebooks/
  M3_Capstone_Code_Starter.ipynb      # Starter notebook for the M3 code outline
src/
  config.py                           # Symbols, timeframes, and parameter settings
  data_pipeline.py                    # Cleaning and resampling helpers
  signals.py                          # Baseline z-score signal logic
  backtest.py                         # Prototype backtest and cost adjustment functions
  metrics.py                          # Risk and performance metrics
  run_synthetic_pipeline.py           # Reproducible synthetic workflow check
outputs/
  m3_synthetic_summary.csv            # Synthetic sanity-check metrics
  m3_synthetic_equity_curve.png       # Synthetic workflow chart
reports/
  m3_temporary_results.md             # Temporary result notes for the report
requirements.txt
README.md
```

## Current status
The repository contains a working synthetic pipeline. The current outputs are not final market findings. They are included to confirm that the pipeline can:

1. Generate or load a price series.
2. Create z-score mean-reversion signals.
3. Convert signals into positions.
4. Apply simple transaction-cost assumptions.
5. Calculate performance and risk metrics.
6. Export a summary table and a chart for reporting.

## How to run

```bash
pip install -r requirements.txt
python src/run_synthetic_pipeline.py
```

The script writes outputs to the `outputs/` folder.

## Next data step
The final project will replace the synthetic sanity-check data with historical 1-minute data for EUR/USD, BTC/USD, XAU/USD, a DAX index proxy, and an S&P 500 index proxy. The raw data will then be cleaned and resampled into 5-minute, 15-minute, 1-hour, and 4-hour bars.

## Important note
The Module 3 report treats these outputs as temporary workflow evidence only. They should not be interpreted as final trading results.
