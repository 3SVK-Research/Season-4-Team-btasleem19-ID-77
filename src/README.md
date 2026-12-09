FinDoc AI — Source Code

FinDoc AI is a prototype for financial invoice extraction, validation, duplicate detection and evidence-based reporting.

1. Project Structure

File| Purpose
"invoice_extractor.py"| Extracts invoice fields from text
"financial_validator.py"| Validates required fields and financial calculations
"fin_doc_pipeline.py"| Connects extraction and validation
"financial_report.py"| Generates reports with findings and evidence
"test_invoice_extractor.py"| Invoice extraction unit tests
"test_financial_validator.py"| Financial validation unit tests
"test_fin_doc_pipeline.py"| Pipeline and reporting integration tests
"test_financial_report.py"| Financial reporting unit tests
"TEST_RESULTS.md"| Detailed test results and verification record

2. Implemented Features

- Extracts invoice number, vendor, date, subtotal, tax and total from invoice text.
- Validates required invoice fields.
- Checks subtotal plus tax against the document total.
- Detects duplicate invoice numbers when multiple invoices are processed together.
- Identifies invalid numeric values and negative amounts.
- Validates date formats and calendar dates.
- Generates readable financial validation reports.
- Displays calculation evidence and recommended human review actions.
- Processes multiple invoice text records through an integrated pipeline.

3. Technology

- Python 3.11
- Python standard library
- Regular expressions for text extraction
- Decimal arithmetic for financial validation
- Unittest for automated testing
- GitHub Actions for continuous integration

4. Running the Project

Run commands from the "src" directory.

Run the integrated pipeline:

python fin_doc_pipeline.py

Run all automated tests:

python -m unittest discover -v

5. Automated Testing

The committed Python modules and test files are executed using GitHub Actions.

Latest verified result:

- Total tests: 34
- Passed: 34
- Failed: 0
- Python version: 3.11
- Workflow: FinDoc AI Python Tests
- Workflow run: #19
- Commit: "3ab09b1"

Test breakdown:

Test Module| Passed| Failed
Financial Validator| 15| 0
Invoice Extractor| 8| 0
Integrated Pipeline| 6| 0
Financial Reporting| 5| 0
Total| 34| 0

See "TEST_RESULTS.md" for detailed test coverage and execution records.

6. Current Limitations

- Extraction currently works with invoice text, not direct PDF files.
- OCR and scanned-document processing are not implemented.
- AI-assisted analysis and explanations are not yet integrated.
- Testing uses sample invoice data and does not establish production-level accuracy.
- Human review is required before acting on flagged invoices.

7. Development Status

Status: Working Python prototype with 34 passing automated tests.

Further development will focus on document ingestion, AI-assisted financial analysis, improved error handling and end-to-end evaluation.
