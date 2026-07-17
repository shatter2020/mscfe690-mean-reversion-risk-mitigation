"""Data loading, validation, and resampling helpers."""
from pathlib import Path
import pandas as pd

OHLCV_AGG = {
    "open": "first",
    "high": "max",
    "low": "min",
    "close": "last",
    "tick_volume": "sum",
    "spread": "last",
}

def load_symbol(data_root: str | Path, symbol: str) -> pd.DataFrame:
    """Load a parquet file and standardize its timestamp index."""
    path = Path(data_root) / f"{symbol}_m1.parquet"
    if not path.exists():
        raise FileNotFoundError(f"Missing data file: {path}")
    df = pd.read_parquet(path)
    df["bar_start_utc"] = pd.to_datetime(df["bar_start_utc"], utc=True)
    df = df.set_index("bar_start_utc").sort_index()
    return df

def resample_ohlcv(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    """Resample M1 OHLCV data into the requested timeframe."""
    if timeframe == "1min":
        return df.dropna(subset=["open", "high", "low", "close"]).copy()
    out = df.resample(timeframe, label="left", closed="left").agg(OHLCV_AGG)
    return out.dropna(subset=["open", "high", "low", "close"])

def coverage_row(symbol: str, df: pd.DataFrame, timeframe: str) -> dict:
    """Return a compact coverage summary for reporting."""
    return {
        "symbol": symbol,
        "timeframe": timeframe,
        "bars": len(df),
        "start": df.index.min().strftime("%Y-%m-%d") if len(df) else None,
        "end": df.index.max().strftime("%Y-%m-%d") if len(df) else None,
        "duplicate_timestamps": int(df.index.duplicated().sum()),
        "missing_close": int(df["close"].isna().sum()) if "close" in df else None,
    }
