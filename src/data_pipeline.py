import pandas as pd


def clean_market_data(df: pd.DataFrame) -> pd.DataFrame:
    """Standardise OHLCV data, sort timestamps, remove duplicates, and forward-fill small gaps."""
    out = df.copy()
    out.index = pd.to_datetime(out.index)
    out = out.sort_index()
    out = out[~out.index.duplicated(keep="last")]
    required = ["open", "high", "low", "close"]
    missing = [c for c in required if c not in out.columns]
    if missing:
        raise ValueError(f"Missing required OHLC columns: {missing}")
    out[required] = out[required].ffill()
    return out


def resample_ohlcv(df: pd.DataFrame, timeframe: str) -> pd.DataFrame:
    """Resample base bars into a target timeframe using standard OHLCV aggregation."""
    agg = {"open": "first", "high": "max", "low": "min", "close": "last"}
    if "volume" in df.columns:
        agg["volume"] = "sum"
    return df.resample(timeframe).agg(agg).dropna()
