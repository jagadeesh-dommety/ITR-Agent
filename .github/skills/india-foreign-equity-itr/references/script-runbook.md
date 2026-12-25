# Optional ITR helper scripts: execution and limits

These are deterministic workpaper tools, not an ITR generator, tax-law engine, or portal client. Use only when the return involves the supported data and the required source files exist. Never pass tax documents to a third-party service. Work in a private temporary directory with mode 0700, create outputs with umask 077, and remove temporary extracts at the end.

## Bundled helper scripts

This generic skill bundles the helper scripts in its own `scripts/` directory:

They contain no taxpayer records. Use them only for supported input formats; their limitations follow.

| Script | Run when | Input/expected output | Limits to disclose |
|---|---|---|---|
| `extract_itr_json.py RETURN.json` | Reviewing a previously filed ITR-1/ITR-2 JSON | Read-only summary of OS, FSI, TR, FA, TTI foreign-asset flag and tax | Only designed for supported ITR-1/2 shapes; JSON schemas change by AY. It redacts selected identifiers but output still contains tax figures; keep local/private. Treat the section-code legend as a hint and verify against that AY. |
| `pdf_text.sh FILE.pdf ...` | Extracting text from notices, statements, Form 67 or instructions | Prints a private `/tmp/pdftext.*` directory with extracted `.txt` files | Requires `pypdf` in `/tmp/pdfenv`; it refuses to install packages. After approval, create the temporary venv/install dependency explicitly. OCR/scanned pages may yield no text; compare page count and visually inspect source. Delete the exact output directory and `/tmp/pdfenv`. |
| `fetch_market_data.py OUTDIR TICKER START` | Valuing foreign-listed shares for a supported market | Downloads public SBI USD TT data and Yahoo daily close/high data | Public internet request; never include private inputs. Check ticker, currency, date coverage, corporate actions, missing rows, and current official rate requirements. The rate data is a third-party archive, not an official tax ruling. |
| `fa_a3_worksheet.py lots.csv px.csv sbi.csv dividends.csv CY OUT.csv` | Building a first-pass A3 worksheet for listed equity lots | Lot CSV headers: `type,acquisition_date,shares[,initial_value_inr][,fmv_usd][,sold_date]`; dividend CSV: `record_date,pay_date,dps_usd` | **Not a final return:** it writes sale proceeds as zero; it does not calculate A2 account totals, transaction-level sale proceeds, all possible corporate actions, or every ITR rule. It uses daily closes for peak, not the fetched intraday high. It trusts supplied lot dates, quantities and initial values and cannot verify their source; mark inferred inputs provisional and reconcile to original confirmations. Compute proceeds and reconcile lot quantities independently. Confirm date coverage and prescribed valuation method. |
| `form67_calc.py payments.csv sbi.csv YYYY-04-01` | Payment-level foreign dividend conversion in USD for the FY | `pay_date,broker,gross_usd,tax_usd[,evidence]`; yields converted payment rows and two rounding totals | It uses a specific previous-month-end conversion convention and contains US dividend/Article 10 assumptions. It does **not** determine FTC eligibility or Indian tax attributable, does not support all currencies/treaties/income types, and isn't a complete Form 67. Verify Rule 115/128 for the AY and each income/tax type. |

## Invocation examples

Use explicit paths and a private output directory; replace placeholders only with paths the user has authorized:

```bash
SCRIPTS="<skill-directory>/scripts"
python3 "$SCRIPTS/extract_itr_json.py" "/authorized/path/return.json"
bash "$SCRIPTS/pdf_text.sh" "/authorized/path/notice.pdf"
python3 "$SCRIPTS/fetch_market_data.py" "/private/output" "TICKER" "YYYY-MM-DD"
python3 "$SCRIPTS/fa_a3_worksheet.py" lots.csv prices.csv rates.csv dividends.csv CY output.csv
python3 "$SCRIPTS/form67_calc.py" payments.csv rates.csv YYYY-04-01 > form67-workpaper.txt
```

`fa_a3_worksheet.py` writes its output file. `form67_calc.py` prints the payment table and totals to stdout; capture it only to a private workpaper if a file is required. Do not glob a directory of tax records or send records to an external tool.

## Safe execution workflow

1. Confirm with the user the scope of any current network access or package installation. Do not download market data unless the user needs foreign-asset valuation and public internet access is allowed.
2. Inventory source files; never use guessed paths or process every file in a directory indiscriminately. Copy only needed, redacted inputs into a private work directory.
3. Validate each CSV header, currency, period and row count before execution. Preserve original sources unchanged.
4. Run only the matching script with explicit file paths. Capture stdout privately; report the exact script, inputs/period, output file and any warnings.
5. Independently recompute or reconcile material outputs to a broker/statement/return source. A successful process exit does not prove a correct tax treatment or validate inferred lot data.
6. Record uncovered calculations (e.g. A2, sale proceeds, tax attributable, legal eligibility) as separate workpapers; never assume a script filled them.
7. Do not create or hand-edit an ITR JSON. Enter verified amounts in the correct AY's official utility and run the independent verifier.
8. Remove private temporary files and outputs once the user has the needed deliverable; leave no secrets or case figures in the reusable skill.

If `pdf_text.sh` reports missing `pypdf`, stop and request approval before running `python3 -m venv /tmp/pdfenv` and `/tmp/pdfenv/bin/pip install pypdf`.

If shell/path approval blocks execution, stop and state which script and permission are blocked. Do not infer the output, reconstruct it from reading the script, stage/copy the helper to another path, or retry a different route to bypass the boundary. Continue with non-execution review only if clearly labeled as unverified, or ask the user to authorize access in an interactive session.

## Minimal, synthetic validation fixture formats

When testing a script, use wholly synthetic data in `/tmp` (no taxpayer documents), assert output row counts/totals, and delete the test directory with a `trap` even on failure. Never claim the actual return was validated merely because a script passed a synthetic test.
