from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from config import CONFIG
from data_pipeline import clean_market_data
from signals import generate_zscore_signals, simple_position_from_signals
from backtest import backtest
from metrics import performance_summary

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs"
REPORTS = ROOT / "reports"
OUTPUTS.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)

# Synthetic data is used only to confirm that the pipeline runs.
rng = np.random.default_rng(42)
idx = pd.date_range("2025-01-01", periods=2000, freq="5min")
price = [100.0]
for _ in range(1, len(idx)):
    shock = rng.normal(0, 0.12)
    pull = 0.03 * (100 - price[-1])
    price.append(price[-1] + pull + shock)

synthetic = pd.DataFrame({"close": price}, index=idx)
synthetic["open"] = synthetic["close"].shift(1).fillna(synthetic["close"])
synthetic["high"] = synthetic[["open", "close"]].max(axis=1)
synthetic["low"] = synthetic[["open", "close"]].min(axis=1)
synthetic = clean_market_data(synthetic[["open", "high", "low", "close"]])

signals = generate_zscore_signals(
    synthetic["close"], CONFIG["window"], CONFIG["entry_z"], CONFIG["exit_z"]
)
position = simple_position_from_signals(signals)
results = backtest(synthetic["close"], position, CONFIG["fee_bps"], CONFIG["slippage_bps"])
summary = performance_summary(results)
summary.to_csv(OUTPUTS / "m3_synthetic_summary.csv", header=["value"])

ax = results["equity"].plot(title="M3 Synthetic Pipeline Check: Equity Curve")
ax.set_xlabel("Date")
ax.set_ylabel("Growth of $1")
plt.tight_layout()
plt.savefig(OUTPUTS / "m3_synthetic_equity_curve.png", dpi=150)

with open(REPORTS / "m3_temporary_results.md", "w", encoding="utf-8") as f:
    f.write("# M3 Temporary Results\n\n")
    f.write("These results are generated from synthetic data only. They are not final empirical evidence.\n\n")
    f.write(summary.to_markdown())
    f.write("\n\nNext step: replace the synthetic data with real 1-minute data for the selected instruments and lock the out-of-sample testing window.\n")

print(summary)
