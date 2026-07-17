"""Run the M4 preliminary 15-minute out-of-sample sanity check."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from config import SYMBOLS, COST_RATE, PRELIM_TIMEFRAME, PRELIM_TEST_START, PRELIM_TEST_END, Z_WINDOW, ENTRY_Z, EXIT_Z, STOP_LOSS, TAKE_PROFIT, MAX_HOLDING_BARS, TARGET_BAR_VOL
from data_pipeline import load_symbol, resample_ohlcv, coverage_row
from strategy import zscore_positions, risk_controlled_positions
from metrics import performance_metrics

def run(data_root: str | Path, output_dir: str | Path = "outputs"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    rows, coverage, equities = [], [], {}
    for symbol in SYMBOLS:
        raw = load_symbol(data_root, symbol)
        bars = resample_ohlcv(raw, PRELIM_TIMEFRAME)
        coverage.append(coverage_row(symbol, bars.loc["2024-01-01":"2026-06-30"], PRELIM_TIMEFRAME))
        test = bars.loc[PRELIM_TEST_START:PRELIM_TEST_END]
        close = test["close"]
        strategies = {
            "Baseline z-score": zscore_positions(close, Z_WINDOW, ENTRY_Z, EXIT_Z)[0],
            "Risk-controlled z-score": risk_controlled_positions(close, Z_WINDOW, ENTRY_Z, EXIT_Z, STOP_LOSS, TAKE_PROFIT, MAX_HOLDING_BARS, 96, TARGET_BAR_VOL)[0],
        }
        for name, position in strategies.items():
            metrics, equity = performance_metrics(close, position, COST_RATE[symbol])
            metrics.update({"symbol": symbol, "strategy": name, "timeframe": PRELIM_TIMEFRAME})
            rows.append(metrics)
            equities[(symbol, name)] = equity
    results = pd.DataFrame(rows)
    coverage = pd.DataFrame(coverage)
    results.to_csv(output_dir / "m4_preliminary_results_15min_2026H1.csv", index=False)
    coverage.to_csv(output_dir / "m4_data_coverage_15min.csv", index=False)
    return results, coverage, equities

if __name__ == "__main__":
    results, coverage, equities = run("../data/Capstone_Data", "../outputs")
    print(coverage)
    print(results)
