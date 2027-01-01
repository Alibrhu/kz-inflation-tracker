"""
Price index math, shared by the website (app.py) and the study (research/analysis.py).
"""

import numpy as np
import pandas as pd

import basket

MAX_DAILY_JUMP = 3.0       # price ×3 or ÷3 in one step is treated as a data error / pack change
FULL_DAY_SHARE = 0.7       # a day with fewer rows than 70% of the median day is an incomplete collection
MIN_GROUP_PRODUCTS = 3


def drop_partial_days(df: pd.DataFrame) -> pd.DataFrame:
    """Removes days when the scraper got only part of the catalog."""
    per_day = df.groupby("date").size()
    full = per_day.index[per_day >= FULL_DAY_SHARE * per_day.median()]
    return df[df["date"].isin(full)]


def wide_prices(df: pd.DataFrame) -> pd.DataFrame:
    """Table: one row per day, one column per product, in-stock prices only."""
    in_stock = df[~df["out_of_stock"] & (df["price_kzt"] > 0)]
    return in_stock.pivot_table(index="date", columns="product_id", values="price_kzt", aggfunc="last")


def chain_index(wide: pd.DataFrame) -> pd.Series:
    """
    Chained Jevons index: geometric mean of day-to-day price ratios, 100 on day one.

    A product missing for a few days keeps its last known price until it returns. Without
    this, a price rise that happened while the product was away would be lost.
    """
    filled = wide.ffill()
    ratios = filled / filled.shift(1)
    ratios = ratios.where((ratios < MAX_DAILY_JUMP) & (ratios > 1 / MAX_DAILY_JUMP))
    daily = np.exp(np.log(ratios).mean(axis=1, skipna=True)).fillna(1.0)
    daily.iloc[0] = 1.0
    return 100 * daily.cumprod()


def group_weights() -> dict:
    """CPI weights of the groups we can measure. 'rest' = other food, fresh meat left out."""
    rest = basket.FOOD_WEIGHT - basket.MEAT_WEIGHT - sum(basket.WEIGHTS.values())
    return {**basket.WEIGHTS, "rest": rest}


def weighted_index(food: pd.DataFrame) -> tuple[pd.Series, pd.Series]:
    """
    Index where each food group counts as much as in household spending.
    Returns the index and each group's contribution to its change, in percentage points.
    """
    key = food["group"].where(food["group"].isin(basket.WEIGHTS), "rest")
    days = pd.DatetimeIndex(sorted(food["date"].unique()))
    parts = {}
    for name, g in food.groupby(key):
        parts[name] = chain_index(wide_prices(g).reindex(days))
    weights = pd.Series(group_weights()).reindex(parts).astype(float)
    weights /= weights.sum()
    table = pd.DataFrame(parts)
    contribution = (table.iloc[-1] - 100) * weights
    return (table * weights).sum(axis=1), contribution.sort_values(ascending=False)


def monthly_change(index: pd.Series, min_days: int) -> pd.Series:
    """Change of the average monthly index level, %, for months with enough days."""
    m = index.groupby(index.index.to_period("M")).agg(["mean", "count"])
    ok = (m["count"] >= min_days) & (m["count"].shift(1) >= min_days)
    return ((m["mean"] / m["mean"].shift(1) - 1) * 100)[ok]
