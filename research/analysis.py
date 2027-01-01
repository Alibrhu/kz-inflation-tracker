"""
All numbers and charts of research/article.md. Run from the project folder:

    pip install matplotlib
    python research/analysis.py
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import basket  # noqa: E402
from i18n import GROUPS, STAPLES  # noqa: E402
from indices import chain_index, drop_partial_days, group_weights, monthly_change, weighted_index, wide_prices  # noqa: E402

HERE = ROOT / "research"
BLUE, ORANGE, GREEN, GREY = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984"
MIN_DAYS = 15
RU = GROUPS["ru"]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "axes.axisbelow": True, "figure.dpi": 150})


def load() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "data" / "prices.csv", dtype={"product_id": str}, parse_dates=["date"])
    df = df.drop_duplicates(["date", "store", "product_id"], keep="last")
    latest = df.sort_values("date").drop_duplicates("product_id", keep="last")
    df["group"] = df["product_id"].map(
        {p: basket.classify(n, c) for p, n, c in zip(latest["product_id"], latest["name"], latest["subcategory"])})
    df["plain"] = df["name"].str.replace("*", "").str.strip().str.lower()
    return drop_partial_days(df)


def official_items(month: str) -> pd.Series:
    """Official index of each food item in Shymkent vs the previous month"""
    ws = openpyxl.load_workbook(HERE / "sources" / f"shymkent_cpi_{month}.xlsx", data_only=True)["2"]
    return pd.Series({str(r[0]).strip(): r[1] for r in ws.iter_rows(values_only=True)
                      if r[0] and isinstance(r[1], (int, float))})


def line(title: str, index: pd.Series) -> None:
    m = monthly_change(index, MIN_DAYS)
    print(f"{title:42} Nov {m.iloc[0]:+.2f}%  Dec {m.iloc[1]:+.2f}%  whole period {index.iloc[-1] - 100:+.2f}%")


df = load()
food = df[~df["group"].isin(basket.NOT_FOOD)]
wide = wide_prices(food)
print(f"{df['date'].nunique()} full days, {df['date'].min().date()} to {df['date'].max().date()}, "
      f"{len(df)} prices, {df['product_id'].nunique()} products, {food['product_id'].nunique()} of them food\n")

# ---- 1. index, two ways of counting
equal = chain_index(wide)
weighted, contribution = weighted_index(food)
no_cucumber, _ = weighted_index(food[food["plain"] != "огурцы"])
no_cuc_tom, _ = weighted_index(food[~food["plain"].isin(["огурцы", "помидоры тепличные"])])
line("equal weights", equal)
line("spending weights", weighted)
line("spending weights, no cucumbers", no_cucumber)
line("spending weights, no cucumbers, tomatoes", no_cuc_tom)
before = weighted[weighted.index <= "2026-12-22"].iloc[-1] - 100
print(f"spending weights up to 22 Dec: {before:+.2f}%")
print("\nweights, %:", {k: round(v / sum(group_weights().values()) * 100, 1) for k, v in group_weights().items()})
print("contributions, pp:", contribution.round(2).to_dict())

# how much depends on which products happened to be in the sample
rng = np.random.default_rng(0)
filled = wide.ffill()
steps = np.log(filled / filled.shift(1))
steps = steps.where(steps.abs() < np.log(3)).to_numpy()
month = wide.index.month.to_numpy()
draws = []
for _ in range(1000):
    pick = rng.integers(0, steps.shape[1], steps.shape[1])
    s, n = np.nansum(steps[:, pick], axis=1), np.sum(~np.isnan(steps[:, pick]), axis=1)
    level = np.exp(np.cumsum(s / np.maximum(n, 1)))
    draws.append([level[month == 11].mean() / level[month == 10].mean() - 1, level[-1] - 1])
low, high = np.percentile(np.array(draws) * 100, [2.5, 97.5], axis=0)
print(f"equal weights, 95% interval: Nov {low[0]:+.2f}..{high[0]:+.2f}%, whole period {low[1]:+.2f}..{high[1]:+.2f}%")

# ---- 2. how many products moved at all
steady = wide.loc[:, wide.iloc[:7].notna().any() & wide.iloc[-7:].notna().any()]
ratio = steady.ffill().iloc[-1] / steady.bfill().iloc[0]
group_of = food.drop_duplicates("product_id").set_index("product_id")["group"].reindex(steady.columns)
print(f"\nsold in the first and last week: {steady.shape[1]} foods; changed at least once "
      f"{(steady.nunique() > 1).mean():.1%}; ended higher {(ratio > 1.001).mean():.1%}, lower {(ratio < 0.999).mean():.1%}")
moved = pd.DataFrame({"n": group_of.value_counts(), "up": (ratio > 1.001).groupby(group_of).mean(),
                      "changed": (steady.nunique() > 1).groupby(group_of).mean()}).sort_values("up", ascending=False)
print(moved.assign(up=(moved["up"] * 100).round(), changed=(moved["changed"] * 100).round()).to_string())

# ---- 3. November, group by group, store vs official
OFFICIAL_NAME = {"vegetables": "Овощи", "fruit": "Фрукты, ягоды и орехи", "milk": "Молоко", "eggs": "Яйца, 1 категории",
                 "oils": "Масла и жиры", "sausage": "Колбасы", "cheese": "Сыр и творог", "fermented": "Кисломолочные продукты",
                 "bread": "Хлеб", "drinks": "Безалкогольные напитки"}
nov = official_items("2026-11")
rows = []
for g, name in OFFICIAL_NAME.items():
    ours = monthly_change(chain_index(wide_prices(food[food["group"] == g]).reindex(wide.index)), MIN_DAYS).iloc[0]
    rows.append((RU[g], round(ours, 1), round(nov[name] - 100, 1)))
table = pd.DataFrame(rows, columns=["group", "store", "official"])
print("\nNovember vs October, %\n", table.to_string(index=False))
print("correlation:", round(table["store"].corr(table["official"]), 2),
      "without vegetables:", round(table.iloc[1:]["store"].corr(table.iloc[1:]["official"]), 2))

# ---- 4. price levels, store vs city average
weekly = pd.read_csv(ROOT / "data" / "official_weekly.csv", parse_dates=["date"]) \
    .pivot(index="date", columns="product", values="shymkent_kzt")
start, end = pd.Timestamp("2026-09-30"), pd.Timestamp("2026-12-29")
rows = []
for item, (store_name, _) in STAPLES.items():
    ours = df[df["plain"] == store_name].set_index("date")["price_kzt"].sort_index()
    a, b = ours[:start].iloc[-1], ours[:end].iloc[-1]
    c, d = weekly.loc[start, item], weekly.loc[end, item]
    rows.append((item, a, b, (b / a - 1) * 100, c, d, (d / c - 1) * 100, a / c, b / d))
levels = pd.DataFrame(rows, columns=["item", "store 30.09", "store 27.12", "store %", "city 30.09", "city 29.12", "city %",
                                     "times 30.09", "times 27.12"])
print("\n", levels.round(1).to_string(index=False))
cuc = df[df["plain"] == "огурцы"].set_index("date")["price_kzt"].sort_index()
print("cucumbers from 7 Oct: store", round((cuc.iloc[-1] / cuc[:"2026-10-07"].iloc[-1] - 1) * 100), "% city",
      round((weekly.loc[end, "Огурцы"] / weekly.loc["2026-10-07", "Огурцы"] - 1) * 100), "%")

# ---- charts
fmt = matplotlib.dates.DateFormatter("%d.%m")
fig, ax = plt.subplots(figsize=(8, 4.2))
for s, c, name, style in [(weighted, GREEN, "с учётом трат семьи", "-"), (no_cucumber, GREEN, "с учётом трат, без огурцов", ":"),
                          (equal, BLUE, "все товары равны", "-")]:
    ax.plot(s.index, s, color=c, lw=2, ls=style)
    ax.annotate(f"{name}\n{s.iloc[-1] - 100:+.1f}%".replace(".", ","), (s.index[-1], s.iloc[-1]), xytext=(8, 0),
                textcoords="offset points", va="center", fontsize=10)
ax.set_ylabel("28 сентября = 100")
ax.xaxis.set_major_formatter(fmt)
ax.set_xlim(equal.index[0], equal.index[-1] + pd.Timedelta(days=1))
fig.savefig(HERE / "figures" / "index.png", bbox_inches="tight")

fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
for ax, (item, store_name) in zip(axes, [("Огурцы", "огурцы"), ("Помидоры", "помидоры тепличные")]):
    ours = df[df["plain"] == store_name].set_index("date")["price_kzt"].sort_index()
    city = weekly.loc[start:, item]
    ax.step(ours.index, ours, color=BLUE, lw=2, where="post", label="магазин в Glovo")
    ax.plot(city.index, city, color=ORANGE, lw=2, marker="o", ms=4, label="средняя по Шымкенту")
    ax.set_title(item, loc="left", fontweight="bold")
    ax.xaxis.set_major_formatter(fmt)
    ax.xaxis.set_major_locator(matplotlib.dates.MonthLocator())
    ax.set_ylim(0)
axes[0].set_ylabel("тенге")
axes[0].legend(frameon=False, loc="upper left")
fig.savefig(HERE / "figures" / "levels.png", bbox_inches="tight")

p = pd.read_csv(HERE / "sources" / "perceived_inflation.csv")
fig, ax = plt.subplots(figsize=(9, 4))
x = np.arange(len(p))
ax.plot(x, p["perceived_pct"], color=BLUE, lw=2, marker="o", ms=5, label="как оценивают люди (медиана опроса)")
ax.plot(x, p["official_pct"], color=ORANGE, lw=2, marker="o", ms=5, label="официальная инфляция за 12 месяцев")
ax.axvline(9.5, color=GREY, lw=1, ls="--")
ax.text(0, 2, "декабрь каждого года", color=GREY)
ax.text(10, 2, "2026 год по месяцам", color=GREY)
names = ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя"]
ax.set_xticks(x, ["’" + m[2:4] if i < 10 else names[i - 10] for i, m in enumerate(p["month"])], fontsize=9)
ax.set_ylabel("%")
ax.set_ylim(0, 24)
ax.legend(frameon=False, loc="upper right")
fig.savefig(HERE / "figures" / "perception.png", bbox_inches="tight")
