import pandas as pd


def generate_zscore_signals(close: pd.Series, window: int, entry_z: float, exit_z: float) -> pd.DataFrame:
    """Create long/short z-score mean-reversion entries and exits."""
    rolling_mean = close.rolling(window).mean()
    rolling_std = close.rolling(window).std()
    z_score = (close - rolling_mean) / rolling_std

    signals = pd.DataFrame(index=close.index)
    signals["z_score"] = z_score
    signals["long_entry"] = z_score <= -entry_z
    signals["long_exit"] = z_score >= -exit_z
    signals["short_entry"] = z_score >= entry_z
    signals["short_exit"] = z_score <= exit_z
    return signals.dropna()


def simple_position_from_signals(signals: pd.DataFrame) -> pd.Series:
    """Convert entry/exit booleans to a position series: 1 long, -1 short, 0 flat."""
    position = pd.Series(0.0, index=signals.index)
    current = 0.0
    for timestamp, row in signals.iterrows():
        if current == 0:
            if row["long_entry"]:
                current = 1.0
            elif row["short_entry"]:
                current = -1.0
        elif current == 1.0 and row["long_exit"]:
            current = 0.0
        elif current == -1.0 and row["short_exit"]:
            current = 0.0
        position.loc[timestamp] = current
    return position
