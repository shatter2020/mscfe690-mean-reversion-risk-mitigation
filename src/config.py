"""Configuration for the MScFE 690 M4 mean-reversion proposal notebook."""
from pathlib import Path

SYMBOLS = ["EURUSD", "XAUUSD", "GER30", "US500", "NAS100"]
TIMEFRAMES = ["1min", "5min", "15min", "1h", "4h"]
BASE_TIMEFRAME = "1min"
PRELIM_TIMEFRAME = "15min"
DEVELOPMENT_START = "2024-01-01"
DEVELOPMENT_END = "2025-12-31"
PRELIM_TEST_START = "2026-01-01"
PRELIM_TEST_END = "2026-06-30"

Z_WINDOW = 96
ENTRY_Z = 1.5
EXIT_Z = 0.25
STOP_LOSS = 0.005
TAKE_PROFIT = 0.0075
MAX_HOLDING_BARS = 16
TARGET_BAR_VOL = 0.0012

# Preliminary transaction-cost placeholders expressed as return deductions per unit position change.
COST_RATE = {
    "EURUSD": 0.00002,
    "XAUUSD": 0.00006,
    "GER30": 0.00008,
    "US500": 0.00006,
    "NAS100": 0.00008,
}
