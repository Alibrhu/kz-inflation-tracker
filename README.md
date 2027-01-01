# kz-inflation-tracker

Tracking real food prices in Shymkent vs official CPI (stat.gov.kz).

**Site:** https://shymkent-prices.streamlit.app · **Article (in Russian):** [research/article.md](research/article.md)

> Price collection is paused since 30 December 2026: Glovo refuses the scraper's requests, and this project does not
> work around that. Data covers 28 September to 29 December 2026 (28 and 29 December are incomplete).

## Research question

Why do people say food prices rise fastest when official statistics show food rising slower than other goods and services?

## How it works

1. `scraper.py` collects prices of every product in a Shymkent supermarket's online catalog (via Glovo) once a day.
2. GitHub Actions runs it automatically at 09:17 Shymkent time. No computer needs to be on.
3. Each run adds rows to [`data/prices.csv`](data/prices.csv):

| column | meaning |
|---|---|
| date | collection date (Shymkent time) |
| store | store name |
| product_id | stable product ID in the catalog |
| name | product name as listed |
| price_kzt | price in tenge |
| subcategory | store's category (e.g. Молоко) |
| out_of_stock | product unavailable that day |
| on_promo | product on promotion that day |

## Dashboard

`app.py` is a Streamlit site (Kazakh / Russian / English) that shows:

- a food price index counted two ways: all products equal, and weighted by household spending
- price charts for every product
- a comparison with the official monthly CPI for Shymkent, and store prices next to city average prices
- auto-generated key findings

| file | what it does |
|---|---|
| `indices.py` | index math, used by the site and by the article |
| `basket.py` | sorts products into food groups, holds the estimated CPI weights |
| `research/analysis.py` | reproduces every number and chart of the article |
| `research/weekly_price_log.xlsx` | table for writing down prices by hand once a week |

Run it locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Refresh official statistics (stat.gov.kz publishes at the start of each month):

```bash
python update_official_cpi.py      # monthly CPI for Shymkent
python update_official_weekly.py   # weekly average prices of 31 foods
```

## Planned

- Add official data for December 2026
- Record prices of 29 basic foods by hand every week
- Ask Glovo and the store for permission to collect prices

## Limitations

- Online delivery prices can differ from shelf prices.
- One store is not the whole city.
- Group weights are estimated from published contributions to inflation and are national, not local.
- The weighted index depends heavily on a few vegetables.

Data is collected for non-commercial student research.
