#!/usr/bin/env python3
"""Form 67 / Schedule FSI-TR computation from foreign dividend payments.

Usage: form67_calc.py payments.csv sbi_usd.csv FY_START(YYYY-04-01)
payments.csv columns: pay_date,broker,gross_usd,tax_usd[,evidence]
Each payment converted at SBI TT on the last day of the month before the payment
(Rule 115 for income, Rule 128 for tax). Only payments inside the FY are used.
"""
import csv, sys, datetime as dt
from common import D, load_sbi, prev_month_end

pay, sbi, fy = sys.argv[1], sys.argv[2], D(sys.argv[3])
tt = load_sbi(sbi)
fy_end = fy.replace(year=fy.year + 1) - dt.timedelta(days=1)
ti = tt_ = gu = tu = ui = ut = 0
print("| Pay date | Broker | Gross $ | Tax $ | SBI TT (date) | Income ₹ | Tax ₹ |")
print("|---|---|---:|---:|---|---:|---:|")
for r in sorted(csv.DictReader(open(pay)), key=lambda r: r["pay_date"]):
    d = D(r["pay_date"])
    if not fy <= d <= fy_end:
        continue
    rd = prev_month_end(d); rate = tt(rd)
    g, t = float(r["gross_usd"]), float(r["tax_usd"])
    i, x = round(g * rate), round(t * rate)
    ti += i; tt_ += x; gu += g; tu += t; ui += g * rate; ut += t * rate
    print(f"| {d} | {r['broker']} | {g:.2f} | {t:.2f} | {rate:.2f} ({rd}) | {i:,} | {x:,} |")
print(f"| **Total** | | **{gu:.2f}** | **{tu:.2f}** | | **{ti:,}** | **{tt_:,}** |")
print(f"\nSum of rounded rows: income {ti:,}; tax {tt_:,}. Rounded from unrounded sum: income {round(ui):,}; tax {round(ut):,}.")
print("Use ONE convention consistently in Form 67, FSI, TR, OS and the attached table (differences of a few rupees are immaterial).")
print(f"Effective foreign rate {tu/gu*100:.1f}%")
print("Credit is subject to the applicable statutory/treaty limit and Indian tax attributable to that income. Verify the source-country treaty article and rate for this AY.")
