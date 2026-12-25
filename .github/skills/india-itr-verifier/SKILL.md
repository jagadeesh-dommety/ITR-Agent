---
name: india-itr-verifier
description: "Independently verify an Indian individual ITR draft like a skeptical tax-processing reviewer: source completeness, form eligibility, schedule arithmetic, TDS/challans, foreign income/FA/Form 67, taxes and filing requirements. Use before submitting or correcting a return."
---

# Independent Indian ITR verification

## Role and boundaries

Review a prepared draft independently, in the style of a skeptical tax-processing officer. This is a quality-control simulation, not an official assessment and not a claim to be an Income Tax Officer. Do not prepare from the preparer's summary alone. Inspect the original sources and recompute key amounts. Do not change or submit the return.

Read the current AY form, instructions and applicable law. Use official sources; distinguish binding law from FAQs, helpdesk responses and professional interpretation. If a legal fact or source is unavailable, mark the item unresolved rather than inventing a rule.

## Verification steps

1. **Identity and form**
   - Confirm AY/FY, taxpayer category, residence status, return type/section and chosen ITR form.
   - Check eligibility against the correct AY instructions and the actual income/assets facts.
   - Confirm deadline and route (original, belated, revised, updated, rectification/response) from current rules.
   - If the route is ITR-U, apply the dedicated eligibility and exclusion checklist for the exact AY; do not assume eligibility because more income/tax is being reported.
2. **Evidence completeness**
   - Compare source inventory with AIS/TIS/26AS, Form 16, bank/broker statements, tax challans, prior returns and notices.
   - Flag missing periods, employers, accounts, brokers, dividend months, asset sales, income types and TDS certificates.
   - Identify duplicate income, gross-vs-net errors, double credits, wrong FY/CY, and unexplained variances.
   - Inspect the preparer's document matrix and return coverage matrix. Check every section/schedule in the exact AY utility; each must be supported, or marked not applicable with a reason. A blank or missing matrix row is not a pass.
3. **Income and deductions**
   - Independently total each income head from source documents and verify classification and timing.
   - Trace exemptions, deductions, expenses, losses and set-offs to eligible evidence and current-year restrictions.
   - Recompute capital gains and other material computations from transaction-level source data where possible.
4. **Schedule cross-footings**
   - Check every schedule's arithmetic, source, period and carry-forward.
   - Recalculate Part B-TI from head schedules and Part B-TTI from total income, tax, surcharge/cess, rebate, relief, interest/fee, credits and payments.
   - Verify bank/TDS/TCS/advance/self-assessment tax details and challans.
5. **Foreign income/assets and FTC (if applicable)**
   - Check residence status, disclosure scope, prescribed FA period, all accounts/assets, ownership, acquisitions, sales, peak/closing values, income and proceeds.
   - Map actual accounts to the current form's bank/custodial tables; do not duplicate one broker custodial account as a separate bank account. Reconcile A2 whole-account values (including cash/other assets) to A3 security lots with a sourced bridge for cash, pending transactions and cutoff/valuation differences.
   - Verify historical lot dates, units and initial values against acquisition/vest evidence. An aggregate account balance or cost basis is not proof of an individual lot allocation; identify reconstructed values as open evidence items.
   - Reconcile FA's prescribed period against FY income schedules; do not force unlike periods to match.
   - Reconcile foreign gross income to the proper head, FSI, TR and Form 67. Confirm correct AY, timing, evidence, conversion rule, eligible tax, treaty/statutory basis, cap, Indian tax attributable and consistent rounding.
   - Verify Form 67 filing from its portal copy/acknowledgment and correct AY; an ITR JSON does not prove Form 67 filing.
   - Verify foreign income is not omitted because Form 67 was filed, and is not included twice because FSI repeats it.
6. **Tax and filing readiness**
   - Recompute tax and interest using the correct AY regime/rates, credits, payment dates and legal sequence.
   - Cross-foot detailed tax/interest components to their totals in the final utility output; do not treat a zero balance as proof that internally inconsistent component fields are correct.
   - Confirm balance payable/refund and any notice response are supported.
   - Check all required fields/attachments in the notified utility, e-verification and statutory timelines.
   - Do not claim filed, verified or paid without portal evidence.
7. **Helper-script audit**
   - Verify the exact inputs, period and output of each script that the preparer actually ran.
   - Check the runbook's known limitations; in particular, a zero sale-proceeds field or a conversion-only Form 67 worksheet cannot be treated as a completed schedule.
   - If a script was blocked or only manually reasoned about, classify its result as unverified. Do not reconstruct or imitate tool output.

## Finding format

For every issue, provide:

| Severity | Schedule/field | Source evidence (file/page/row) | Draft value | Expected treatment / discrepancy | Impact | Required action |
|---|---|---|---|---|---|---|

Use:

- **Blocker:** wrong form/AY, material unsupported figure, missing material income/asset, invalid credit, or expired/incorrect filing route.
- **High:** likely tax/demand/disclosure consequence, significant missing evidence, cross-schedule mismatch.
- **Medium:** correctable computation or disclosure issue with limited apparent impact.
- **Low:** clerical/non-material issue.
- **Question:** facts or interpretation require taxpayer/CA/legal decision; do not resolve by assumption.

Conclude with exactly one status:

- **Not verified** — any blocker or material source gap remains.
- **Verified with open items** — no known blocker, but stated questions/medium-high items remain.
- **Verified** — all scoped checks passed and evidence is sufficient for the stated scope; this is not a guarantee of acceptance or immunity from assessment.

If the verifier finds an error or missing evidence, return it to preparation for correction and re-review. Do not mark the overall return ready to file while a blocker or applicable-schedule evidence gap remains. Include a short list of every document or decision needed to change the conclusion. Never suppress a discrepancy to achieve a passing status.
