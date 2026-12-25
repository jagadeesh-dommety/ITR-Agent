#!/usr/bin/env python3
"""Download SBI TT buying rates (USD) and daily stock prices.

Usage: fetch_market_data.py OUTDIR TICKER START(YYYY-MM-DD)
Writes OUTDIR/sbi_usd.csv (public sbi-fx-ratekeeper archive) and
OUTDIR/<ticker>_px.csv (date,close,high via Yahoo chart API).
"""
import csv, datetime as dt, json, os, sys, urllib.request

os.umask(0o077)
if len(sys.argv) != 4:
    raise SystemExit("Usage: fetch_market_data.py OUTDIR TICKER START(YYYY-MM-DD)")
out, ticker, start = sys.argv[1:4]
UA = {"User-Agent": "Mozilla/5.0"}
SBI = "https://raw.githubusercontent.com/sahilgupta/sbi-fx-ratekeeper/main/csv_files/SBI_REFERENCE_RATES_USD.csv"

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()

open(os.path.join(out, "sbi_usd.csv"), "wb").write(get(SBI))
p1 = int(dt.datetime.fromisoformat(start).timestamp())
p2 = int(dt.datetime.now().timestamp())
data = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1={p1}&period2={p2}&interval=1d"))
r = data["chart"]["result"][0]
q = r["indicators"]["quote"][0]
with open(os.path.join(out, f"{ticker.lower()}_px.csv"), "w", newline="") as f:
    w = csv.writer(f)
    for ts, c, h in zip(r["timestamp"], q["close"], q["high"]):
        if c is not None:
            w.writerow([dt.datetime.utcfromtimestamp(ts).date().isoformat(), c, h])
print("wrote", out)
