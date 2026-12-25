---
name: india-foreign-equity-itr
description: Research and prepare Indian ITR reporting for foreign employer equity, foreign dividends, Schedule FA, FSI/TR and Form 67. Use for RSUs/ESPPs, foreign brokerage accounts, FTC, revised returns or foreign-asset disclosures.
---

# Foreign equity, Schedule FA, foreign income and Form 67

This skill is generic and stores no taxpayer case history. Use the exact AY, facts, source records and applicable law for each taxpayer.

## Before calculations

1. Read `references/rules.md`, then `references/document-extraction.md`. For portal entry or CSV imports, also read `references/portal-workflow.md`. Use `references/script-runbook.md` before running a helper script.
2. Identify the AY/FY, residency status, filing route, equity instruments, brokers, foreign dividends/taxes, and whether earlier returns or notices are in scope.
3. Inventory the authorized files and record specific gaps. Never assume a missing statement means no asset, sale, income or tax.

## Workflow

1. Inspect filed ITRs, prefill/AIS/26AS, notices/intimations and Form 67 for each AY in scope.
2. Build an acquisition ledger: one row per RSU vest/release or ESPP purchase, with date, quantity, basis/FMV, sales, source reference and evidence status. Reconcile units to broker holdings for each prescribed period; carry forward older lots. An aggregate balance or total cost basis does not by itself verify individual lot dates or values; mark reconstructed lots provisional until supported by source records.
3. Reconcile foreign dividends and withholding payment by payment for the income financial year, including January-March payments from the next calendar year's statements.
4. Calculate foreign income under the correct Indian head and reconcile it to OS, FSI, TR and Form 67. Apply the relevant current-year conversion rule and one consistent rounding method. FSI is a reconciliation of foreign income already included in the return, not an additional income entry.
5. Prepare Schedule FA using the exact period and fields in the AY instructions. Map each real account to the correct table: do not duplicate a custodial broker account as a separate foreign bank account, and disclose underlying equity separately where required. Reconcile A2 full account values (including cash) to A3 lot-level securities with an evidence-based bridge; do not expect the totals to match automatically. For portal CSV entry, use the current AY/schedule template without changing its structure.
6. If a helper script applies, follow the runbook, work locally, retain a private command/output log, and independently tie material totals to source evidence.
7. Check form eligibility, filing route, deadlines, FTC requirements and any separate foreign-asset exposure using current authoritative sources. Escalate material legal judgment to a qualified tax professional.
8. Return a field-entry workpaper, source index, reconciliation, open-items list and verifier handoff. Do not claim filing, payment or e-verification without evidence.

## Privacy and limits

- Never put taxpayer identifiers, credentials, full account numbers or private paths in shared workpapers.
- Do not send tax records to third-party services without specific authorization.
- Use the official ITR utility; never hand-edit filed-return JSON.
- Helper scripts are worksheets only. They do not determine legal eligibility, produce a complete return, or file anything.
