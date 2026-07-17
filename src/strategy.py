"""Signal and risk-control logic for z-score mean-reversion tests."""
import numpy as np
import pandas as pd

def zscore_positions(close: pd.Series, window: int = 96, entry_z: float = 1.5, exit_z: float = 0.25):
    """Create long/short/flat positions from a rolling z-score mean-reversion rule."""
    rolling_mean = close.rolling(window).mean()
    rolling_std = close.rolling(window).std()
    z = ((close - rolling_mean) / rolling_std).rename("z_score")
    position = np.zeros(len(close), dtype=float)
    current = 0.0
    for i, value in enumerate(z.to_numpy()):
        if np.isnan(value):
            current = 0.0
        elif current == 0.0:
            if value <= -entry_z:
                current = 1.0
            elif value >= entry_z:
                current = -1.0
        elif current == 1.0 and value >= -exit_z:
            current = 0.0
        elif current == -1.0 and value <= exit_z:
            current = 0.0
        position[i] = current
    return pd.Series(position, index=close.index, name="position"), z

def risk_controlled_positions(
    close: pd.Series,
    window: int = 96,
    entry_z: float = 1.5,
    exit_z: float = 0.25,
    stop_loss: float = 0.005,
    take_profit: float = 0.0075,
    max_holding: int = 16,
    vol_window: int = 96,
    target_bar_vol: float = 0.0012,
):
    """Create z-score positions with stop-loss, take-profit, time exit, and volatility scaling."""
    rolling_mean = close.rolling(window).mean()
    rolling_std = close.rolling(window).std()
    z = ((close - rolling_mean) / rolling_std).rename("z_score")
    ret = close.pct_change().fillna(0.0)
    rolling_vol = ret.rolling(vol_window).std()
    position = np.zeros(len(close), dtype=float)
    current = 0.0
    entry_price = np.nan
    holding = 0
    for i, (price, value, vol) in enumerate(zip(close.to_numpy(), z.to_numpy(), rolling_vol.to_numpy())):
        if np.isnan(value) or np.isnan(price):
            current = 0.0
            position[i] = 0.0
            continue
        if current != 0.0:
            trade_pnl = current * (price / entry_price - 1.0) if entry_price and not np.isnan(entry_price) else 0.0
            holding += 1
            if trade_pnl <= -stop_loss or trade_pnl >= take_profit or holding >= max_holding:
                current = 0.0
                entry_price = np.nan
                holding = 0
        if current == 1.0 and value >= -exit_z:
            current = 0.0
            entry_price = np.nan
            holding = 0
        elif current == -1.0 and value <= exit_z:
            current = 0.0
            entry_price = np.nan
            holding = 0
        if current == 0.0:
            if value <= -entry_z:
                current = 1.0
                entry_price = price
                holding = 0
            elif value >= entry_z:
                current = -1.0
                entry_price = price
                holding = 0
        scale = 1.0
        if not np.isnan(vol) and vol > 0:
            scale = min(1.0, target_bar_vol / vol)
        position[i] = current * scale
    return pd.Series(position, index=close.index, name="position"), z
