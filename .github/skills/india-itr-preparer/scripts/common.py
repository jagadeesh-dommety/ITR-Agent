"""Shared helpers: SBI TT lookup, Rule 115 rate, price series."""
import csv, datetime as dt
from bisect import bisect_right

D = dt.date.fromisoformat

def load_sbi(path):
    rows = sorted((D(r["DATE"][:10]), float(r["TT BUY"])) for r in csv.DictReader(open(path))
                  if float(r["TT BUY"] or 0) > 0)
    days = [d for d, _ in rows]
    def tt(day):
        """SBI TT buying rate on `day`, or the latest earlier published rate."""
        return rows[bisect_right(days, day) - 1][1]
    return tt

def prev_month_end(day):
    """Rule 115 / Rule 128 date: last day of the month preceding the month of receipt/payment."""
    return day.replace(day=1) - dt.timedelta(days=1)

def load_px(path):
    """CSV rows: date,close[,high]. Returns sorted list of (date, close)."""
    return sorted((D(r[0]), float(r[1])) for r in csv.reader(open(path)) if r and r[0][:1].isdigit())
