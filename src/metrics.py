"""Performance metrics for preliminary mean-reversion tests."""
import numpy as np
import pandas as pd

def performance_metrics(close: pd.Series, position: pd.Series, cost_rate: float, periods_per_year: int = 252 * 24 * 4):
    """Compute net strategy returns and common risk-adjusted performance metrics."""
    returns = close.pct_change().fillna(0.0)
    executed_position = position.shift(1).fillna(0.0)
    turnover = executed_position.diff().abs().fillna(executed_position.abs())
    strategy_return = executed_position * returns - turnover * cost_rate
    equity = (1.0 + strategy_return).cumprod()
    annualized_return = equity.iloc[-1] ** (periods_per_year / max(len(equity), 1)) - 1 if equity.iloc[-1] > 0 else np.nan
    annualized_vol = strategy_return.std() * np.sqrt(periods_per_year)
    downside_vol = strategy_return[strategy_return < 0].std() * np.sqrt(periods_per_year)
    drawdown = equity / equity.cummax() - 1.0
    var_95 = strategy_return.quantile(0.05)
    return {
        "total_return": equity.iloc[-1] - 1.0,
        "annualized_return": annualized_return,
        "annualized_volatility": annualized_vol,
        "sharpe": annualized_return / annualized_vol if annualized_vol > 0 else np.nan,
        "sortino": annualized_return / downside_vol if downside_vol > 0 else np.nan,
        "max_drawdown": drawdown.min(),
        "calmar": annualized_return / abs(drawdown.min()) if drawdown.min() < 0 else np.nan,
        "var_95": var_95,
        "expected_shortfall_95": strategy_return[strategy_return <= var_95].mean(),
        "hit_rate": (strategy_return[strategy_return != 0] > 0).mean(),
        "trades": int((turnover > 0).sum()),
        "turnover": float(turnover.sum()),
        "final_equity": equity.iloc[-1],
    }, equity
