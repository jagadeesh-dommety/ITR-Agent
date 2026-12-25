#!/usr/bin/env python3
"""Summarise a filed ITR JSON (ITR-1/ITR-2): OS, FSI, TR, FA A2/A3, TTI flag, tax.

Usage: extract_itr_json.py return.json
Never edit the original JSON; use this for review only. Output omits PAN/account numbers.
"""
import json, sys

def redact(o):
    if isinstance(o, dict):
        return {k: ("<redacted>" if k in ("TaxIdentificationNo", "PAN", "AadhaarCardNo") else redact(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [redact(x) for x in o]
    return o

j = json.load(open(sys.argv[1]))
form = j.get("ITR", j)
form = next(iter(form.values())) if len(form) == 1 and isinstance(next(iter(form.values())), dict) else form
fi = form.get("Form_ITR2") or form.get("Form_ITR1") or {}
print("Form:", fi.get("FormName"), "AY:", fi.get("AssessmentYear"))
fs = ((form.get("PartA_GEN1") or {}).get("FilingStatus") or form.get("FilingStatus") or {})
print("Filing section code:", fs.get("ReturnFileSec"), "(11=139(1), 17=139(5) revised, 21=139(8A) updated) | OptOutNewTaxRegime:", fs.get("OptOutNewTaxRegime"))
os_ = (form.get("ScheduleOS") or {}).get("IncOthThanOwnRaceHorse", {})
print("OS:", {k: os_.get(k) for k in ("IntrstFrmSavingBank", "IntrstFrmTermDeposit", "DividendGross", "GrossIncChrgblTaxAtAppRate") if k in os_})
if "ITR1_IncomeDeductions" in form:
    inc = form["ITR1_IncomeDeductions"]
    print("ITR1 OS total:", inc.get("IncomeOthSrc"), "| other-income rows:", inc.get("OthersInc"))
for r in (form.get("ScheduleFSI") or {}).get("ScheduleFSIDtls", []):
    print("FSI:", json.dumps(redact(r))[:600])
tr = form.get("ScheduleTR1")
if tr: print("TR:", json.dumps(redact(tr))[:600])
fa = form.get("ScheduleFA") or {}
for r in fa.get("DtlsForeignCustodialAcc", []):
    print("FA A2:", r.get("FinancialInstName"), "opened", r.get("AccOpenDate"), "peak", r.get("PeakBalanceDuringPeriod"),
          "closing", r.get("ClosingBalance"), "credited", r.get("GrossAmtPaidCredited"), r.get("NatureOfAmount"))
a3 = fa.get("DtlsForeignEquityDebtInterest", [])
for r in a3:
    print("FA A3:", r.get("InterestAcquiringDate"), r.get("NameOfEntity"), "init", r.get("InitialValOfInvstmnt"),
          "peak", r.get("PeakBalanceDuringPeriod"), "closing", r.get("ClosingBalance"),
          "income", r.get("TotGrossAmtPaidCredited"), "proceeds", r.get("TotGrossProceeds"))
print("A3 rows:", len(a3), "closing total:", sum(r.get("ClosingBalance", 0) for r in a3))
tti = form.get("PartB_TTI") or {}
print("AssetOutIndiaFlag:", tti.get("AssetOutIndiaFlag"))
for k in ("TaxPayableOnTotInc", "GrossTaxLiability", "TotalTaxRelief", "BalTaxPayable", "RefundDue"):
    v = tti.get(k) or (tti.get("ComputationOfTaxLiability") or {}).get(k)
    if v is not None: print(k, v)
ti = (form.get("PartB-TI") or {})
if ti: print("Total income:", ti.get("TotalIncome"))
