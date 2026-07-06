import numpy as np
import pandas as pd


def max_drawdown(equity: pd.Series) -> float:
    """Return maximum drawdown as a negative decimal."""
    drawdown = equity / equity.cummax() - 1
    return float(drawdown.min())


def performance_summary(bt: pd.DataFrame, periods_per_year: int = 252 * 24 * 12) -> pd.Series:
    """Compute a compact performance report for the prototype backtest."""
    returns = bt["net_return"].dropna()
    total_return = bt["equity"].iloc[-1] - 1
    volatility = returns.std() * np.sqrt(periods_per_year) if returns.std() != 0 else np.nan
    sharpe = (returns.mean() / returns.std()) * np.sqrt(periods_per_year) if returns.std() != 0 else np.nan
    downside = returns[returns < 0].std()
    sortino = (returns.mean() / downside) * np.sqrt(periods_per_year) if downside and downside != 0 else np.nan
    var_95 = returns.quantile(0.05)
    es_95 = returns[returns <= var_95].mean()
    turnover = bt["position"].diff().abs().sum()
    trades = int((bt["position"].diff().abs() > 0).sum())
    return pd.Series({
        "total_return": total_return,
        "annualized_volatility": volatility,
        "sharpe": sharpe,
        "sortino": sortino,
        "max_drawdown": max_drawdown(bt["equity"]),
        "VaR_95": var_95,
        "ES_95": es_95,
        "turnover": turnover,
        "trades": trades,
        "final_equity": bt["equity"].iloc[-1],
    })
