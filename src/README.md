
# FinDoc AI — Source Code

FinDoc AI is a Python prototype for financial invoice extraction, validation, duplicate detection, evidence-based reporting and optional AI-assisted explanations using Adaption.

## Project Structure

- `invoice_extractor.py` — Extracts invoice fields from text.
- `financial_validator.py` — Validates required fields and financial calculations.
- `fin_doc_pipeline.py` — Connects extraction, validation and optional AI explanations.
- `financial_report.py` — Generates reports with findings, evidence and optional AI explanations.
- `adaption_explainer.py` — Uses Adaption to explain supplied validation findings.
- `test_invoice_extractor.py` — Invoice extraction unit tests.
- `test_financial_validator.py` — Financial validation unit tests.
- `test_fin_doc_pipeline.py` — Pipeline and AI integration tests.
- `test_financial_report.py` — Financial reporting unit tests.
- `test_adaption_explainer.py` — Adaption explanation module tests.
- `TEST_RESULTS.md` — Detailed test results and verification record.

## Implemented Features

- Extracts invoice number, vendor, date, subtotal, tax and total from invoice text.
- Validates required invoice fields.
- Checks subtotal plus tax against the document total.
- Detects duplicate invoice numbers when multiple invoices are processed together.
- Identifies invalid numeric values and negative amounts.
- Validates date formats and calendar dates.
- Generates readable financial validation reports.
- Displays calculation evidence and recommended human review actions.
- Processes multiple invoice text records through an integrated pipeline.
- Validates input types before processing.
- Provides optional Adaption AI explanations of existing validation findings.
- Preserves deterministic Python validation as the source of truth.
- Allows AI explanations to be included in financial reports.

## Technology

- Python 3.11
- Python standard library
- Adaption Python SDK
- Regular expressions for text extraction
- Decimal arithmetic for financial validation
- Unittest and mocking for automated testing
- GitHub Actions for continuous integration

## Running the Project

Run commands from the `src` directory.

Run the integrated Python pipeline:

```bash
python fin_doc_pipeline.py
```

Run all automated tests:

```bash
python -m unittest discover -v
```

## Optional Adaption AI Integration

The optional AI-enabled pipeline function is:

```python
process_invoice_texts_with_ai(invoice_texts)
```

It returns:

- Extracted invoice records
- Deterministic validation results
- An AI-generated explanation of supplied findings

Configure the `ADAPTION_API_KEY` environment variable securely before using the AI function.

Never place API keys directly in source code or commit them to the repository.

The ordinary invoice-processing functions do not require an Adaption API request.

Automated tests mock the Adaption client and do not make live API calls.

## Automated Testing

The committed Python modules and test files are executed using GitHub Actions.

### Latest Verified Results

- Total tests: 40
- Passed: 40
- Failed: 0
- Python version: 3.11
- Workflow: FinDoc AI Python Tests
- Workflow run: #40
- Verified integration commit: `ade9ec9`

These results verify automated tests, including mocked Adaption integration. They do not establish that a live Adaption API request has succeeded.

## Current Limitations

- Extraction currently works with invoice text, not direct PDF files.
- OCR and scanned-document processing are not implemented.
- Live Adaption API integration has not yet been verified.
- Testing uses sample invoice data and does not establish production-level accuracy.
- Human review is required before acting on flagged invoices.
- The prototype is not a production financial auditing system.

## Development Status

**Status:** Working Python prototype with 40 passing automated tests and optional Adaption AI explanation integration implemented and unit-tested with mocks.

Further development will focus on live API verification, document ingestion, PDF extraction, OCR, improved error handling and end-to-end evaluation.
