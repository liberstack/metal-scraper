"""Coleta séries de preços (USD). Cada função devolve [[data, preço], ...]."""
from datetime import datetime, timezone

import requests

HEADERS = {"User-Agent": "Mozilla/5.0 (metal-scraper)"}


def _get(url, **params):
    r = requests.get(url, params=params, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r


def yahoo(ticker):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
    res = _get(url, range="3mo", interval="1d").json()["chart"]["result"][0]
    closes = res["indicators"]["quote"][0]["close"]
    return [
        [datetime.fromtimestamp(t, timezone.utc).date().isoformat(), round(c, 4)]
        for t, c in zip(res["timestamp"], closes)
        if c is not None
    ][-30:]


def fred(series_id):
    text = _get("https://fred.stlouisfed.org/graph/fredgraph.csv", id=series_id).text
    rows = (line.split(",") for line in text.strip().splitlines()[1:])
    return [[d, round(float(v), 4)] for d, v in rows if v not in ("", ".")][-24:]


SOURCES = {"yahoo": yahoo, "fred": fred}
