# FinDoc AI — Source Code

FinDoc AI is a Python research prototype for financial invoice extraction, validation, duplicate detection, evidence-based reporting and optional AI-assisted explanations using Adaption.

## Project Structure

- `invoice_extractor.py` — Extracts invoice fields from text.
- `financial_validator.py` — Validates required fields and financial calculations.
- `fin_doc_pipeline.py` — Connects extraction, validation and optional AI explanations.
- `financial_report.py` — Generates financial reports.
- `adaption_explainer.py` — Explains validation findings using Adaption.
- `test_invoice_extractor.py` — Invoice extraction tests.
- `test_financial_validator.py` — Financial validation tests.
- `test_fin_doc_pipeline.py` — Pipeline tests.
- `test_financial_report.py` — Reporting tests.
- `test_adaption_explainer.py` — Adaption module tests.
- `live_adaption_test.py` — Live API verification.
- `TEST_RESULTS.md` — Test results.

## Implemented Features

- Invoice text field extraction.
- Required-field validation.
- Date and numerical value validation.
- Subtotal, tax and total verification.
- Duplicate invoice detection.
- Evidence-based financial reports.
- Multiple invoice processing.
- Optional Adaption AI explanations.
- Human-review recommendations.

## Technology

- Python 3.11
- Adaption Python SDK
- Decimal arithmetic
- Regular expressions
- Unittest
- GitHub Actions

## Running the Project

Run the integrated pipeline:

```bash
python fin_doc_pipeline.py
```

Run automated tests:

```bash
python -m unittest discover -v
```

## Optional Adaption AI Integration

The AI-enabled pipeline function is:

```python
process_invoice_texts_with_ai(invoice_texts)
```

Set the `ADAPTION_API_KEY` environment variable securely before using this feature.

Never place API keys directly in source code or commit them to GitHub.

## Automated Testing

- Total tests: 40
- Passed: 40
- Failed: 0
- Python version: 3.11
- Workflow: FinDoc AI Python Tests

## Live Adaption API Verification

- Workflow: Live Adaption API Test
- Run: #1
- Result: Successful
- Duration: 44 seconds
- Test invoice: `LIVE-TEST-001`

The live API successfully returned an AI explanation of the financial validation finding. The explanation was included in the final report.

The test identified a total mismatch: expected 1180.00, while the invoice showed 1100.00.

## Current Limitations

- Direct PDF extraction is not implemented.
- OCR and scanned-document processing are not implemented.
- Testing uses sample invoice data.
- Human review is required before acting on findings.
- This prototype is not a production financial auditing system.

## Development Status

Working Python research prototype with 40 passing automated tests, deterministic financial validation, evidence-based reporting and successfully verified live Adaption AI integration.
