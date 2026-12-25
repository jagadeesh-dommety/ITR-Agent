#!/usr/bin/env python3
"""Schedule FA (A3 foreign equity) worksheet for one calendar year.

Usage: fa_a3_worksheet.py lots.csv px.csv sbi_usd.csv dividends.csv CY OUT.csv
lots.csv columns: type,acquisition_date,shares[,initial_value_inr][,fmv_usd][,sold_date]
  - initial_value_inr wins if present (e.g. reuse previously filed value);
    else fmv_usd x SBI TT on acquisition date (RSU: vest FMV/cost basis; ESPP: purchase-date FMV).
dividends.csv columns: record_date,pay_date,dps_usd  (company dividend calendar)
Rules applied:
  - include every lot held at ANY time in the CY (acquired <= 31-Dec and not sold before 1-Jan)
  - closing = shares x last close of CY x SBI TT on 31-Dec (0 if sold in CY)
  - peak = max over held days in CY of shares x close x TT(day), never below initial for lots acquired in CY
  - dividend = shares x dps for record dates after acquisition, at TT on last day of month before pay date
"""
import csv, os, sys, datetime as dt
from common import D, load_sbi, load_px, prev_month_end

os.umask(0o077)
lots_p, px_p, sbi_p, div_p, cy, out = sys.argv[1:7]
cy = int(cy); y0, y1 = dt.date(cy, 1, 1), dt.date(cy, 12, 31)
tt = load_sbi(sbi_p); px = [p for p in load_px(px_p) if y0 <= p[0] <= y1]
divs = [(D(r["record_date"]), D(r["pay_date"]), float(r["dps_usd"])) for r in csv.DictReader(open(div_p))]
divs = [d for d in divs if y0 <= d[1] <= y1]
last_close = px[-1][1]; close_rate = tt(y1)
rows = []
for l in csv.DictReader(open(lots_p)):
    acq = D(l["acquisition_date"]); sold = D(l["sold_date"]) if l.get("sold_date") else None
    if acq > y1 or (sold and sold < y0):
        continue
    q = float(l["shares"])
    if l.get("initial_value_inr"):
        init = round(float(l["initial_value_inr"])); basis = "given"
    elif l.get("fmv_usd"):
        init = round(q * float(l["fmv_usd"]) * tt(acq)); basis = "fmv_usd x SBI TT on acquisition"
    else:
        init = ""; basis = "MISSING - need FMV/cost basis"
    held = [(d, c) for d, c in px if d >= acq and (not sold or d <= sold)]
    pd_, pc = max(held, key=lambda x: x[1] * tt(x[0])) if held else (acq, 0)
    peak = round(q * pc * tt(pd_))
    if acq >= y0 and init != "" and init > peak:
        peak = init
    closing = 0 if (sold and sold <= y1) else round(q * last_close * close_rate)
    dv = round(sum(q * dps * tt(prev_month_end(pay)) for rec, pay, dps in divs
                   if acq < rec and (not sold or sold >= rec)))
    rows.append(dict(type=l["type"], acquisition_date=acq.isoformat(), shares=round(q, 4),
                     acquired_before_cy="YES" if acq < y0 else "no", initial_value_inr=init, initial_basis=basis,
                     peak_date=pd_.isoformat(), peak_inr=peak, closing_inr=closing,
                     dividend_inr=dv, sale_proceeds_inr=0))
rows.sort(key=lambda r: (r["acquisition_date"], r["type"]))
tot = dict(type="TOTAL", shares=round(sum(r["shares"] for r in rows), 4),
           initial_value_inr=sum(r["initial_value_inr"] or 0 for r in rows),
           peak_inr=sum(r["peak_inr"] for r in rows), closing_inr=sum(r["closing_inr"] for r in rows),
           dividend_inr=sum(r["dividend_inr"] for r in rows))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows + [tot])
print(f"CY{cy}: {len(rows)} rows; close ${last_close:.2f} x {close_rate} ; totals {tot}")
