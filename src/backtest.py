import pandas as pd


def apply_basic_costs(position: pd.Series, fee_bps: float, slippage_bps: float) -> pd.Series:
    """Apply simple cost when position changes. bps means basis points of notional."""
    turnover = position.diff().abs().fillna(0)
    cost_rate = (fee_bps + slippage_bps) / 10_000
    return turnover * cost_rate


def backtest(close: pd.Series, position: pd.Series, fee_bps: float, slippage_bps: float) -> pd.DataFrame:
    """Backtest a position series using close-to-close returns and basic transaction costs."""
    aligned_close = close.reindex(position.index).ffill()
    gross_return = position.shift(1).fillna(0) * aligned_close.pct_change().fillna(0)
    costs = apply_basic_costs(position, fee_bps, slippage_bps)
    net_return = gross_return - costs
    equity = (1 + net_return).cumprod()
    return pd.DataFrame({
        "close": aligned_close,
        "position": position,
        "gross_return": gross_return,
        "costs": costs,
        "net_return": net_return,
        "equity": equity,
    })
