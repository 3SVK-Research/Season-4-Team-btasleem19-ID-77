FinDoc AI – System Architecture

1. Project Overview

FinDoc AI is a Python-based research prototype for financial invoice text extraction, validation, duplicate identification and evidence-based reporting.

The system uses deterministic Python validation as its source of truth and an optional Adaption AI module to explain existing validation findings.

The main objective is to improve the transparency and reliability of invoice analysis by separating financial calculations from AI-generated explanations.

2. System Architecture

The following diagram represents the processing workflow of FinDoc AI:

              INVOICE TEXT INPUT
                      |
                      v
              INVOICE EXTRACTION
                      |
                      v
            STRUCTURED INVOICE DATA
                      |
                      v
       DATA VALIDATION AND NORMALIZATION
                      |
                      v
          FINANCIAL VALIDATION ENGINE
                      |
             +--------+--------+
             |                 |
             v                 v
       DUPLICATE          OPTIONAL ADAPTION
       DETECTION          AI EXPLANATION
             |                 |
             +--------+--------+
                      |
                      v
          EVIDENCE-BASED REPORT
                 GENERATION
                      |
                      v
                HUMAN REVIEW

Architecture Workflow

1. Invoice text is provided as input.
2. The extraction module identifies supported invoice fields.
3. Extracted values are prepared for validation.
4. The deterministic validation engine checks financial information.
5. Duplicate invoice numbers are identified across processed records.
6. The optional Adaption module explains existing validation findings.
7. The reporting module generates an evidence-based report.
8. A human reviews the results before making financial decisions.

3. Architecture Components

3.1 Document Input

Accepts invoice information supplied as text.

Direct PDF and scanned-document input are planned future features.

3.2 Invoice Extraction

Extracts supported invoice fields, including:

- Invoice number
- Vendor name
- Invoice date
- Subtotal
- Tax
- Total amount

3.3 Data Validation and Normalization

Prepares extracted invoice values for financial checks and verifies supported data types and formats.

3.4 Financial Validation Engine

Performs deterministic checks for:

- Missing required fields
- Invalid numerical values
- Negative financial amounts
- Invalid dates
- Subtotal, tax and total inconsistencies

3.5 Duplicate Detection

Checks invoice numbers across multiple processed invoices and identifies possible duplicate records for human review.

A duplicate match is not proof of fraud.

3.6 Optional Adaption AI Explanation

The optional AI module explains supplied validation findings using the Adaption platform.

The AI module must:

- Explain only the supplied evidence.
- Avoid inventing financial values or findings.
- Preserve deterministic validation statuses.
- Avoid independently declaring an invoice fraudulent.
- Recommend human review where issues are identified.

Live Adaption API verification remains pending.

3.7 Financial Reporting

Generates a readable report containing extracted invoice information, validation results, calculation evidence and optional AI explanations.

3.8 Human Review

The generated report supports human review. FinDoc AI is a research prototype and does not replace professional financial auditing.

4. Technology Stack

- Python — Core implementation.
- Python standard library — Extraction, validation and reporting.
- Adaption SDK — Optional AI explanations.
- GitHub — Version control.
- GitHub Actions — Automated testing.
- Python unittest — Unit and integration tests.

5. Testing and Verification

The latest recorded GitHub Actions run completed successfully with 40 automated tests and no test failures.

5.1 Latest Test Breakdown

- Adaption Explanation: 9 tests passed.
- Integrated Pipeline: 12 tests passed.
- Financial Reporting: 6 tests passed.
- Financial Validation: 13 tests passed.

Total: 40 tests passed.

5.2 Testing Environment

- Python version: 3.11
- Workflow: FinDoc AI Python Tests
- Test framework: Python unittest
- Execution: GitHub Actions
- Test command: "python -m unittest discover -v"

5.3 Testing Coverage

Testing covers:

- Input validation
- Financial calculations
- Date checks
- Duplicate detection
- Integrated processing
- Report generation
- Optional AI explanation behavior

Adaption integration tests use mocked responses. No live Adaption API request is made during automated testing.

These results demonstrate prototype-level software testing, not production-level financial accuracy.

6. Security and Reliability

The project follows these security and reliability practices:

- API keys are stored in GitHub repository secrets.
- API credentials are not included in source code.
- Deterministic Python validation remains authoritative.
- AI explanations are limited to supplied findings.
- Synthetic or non-confidential invoice data should be used for demonstrations.
- Human review is required before financial decisions.

7. Current Implementation Status

Implemented:

- Invoice text extraction
- Financial validation
- Duplicate detection
- Integrated processing pipeline
- Evidence-based reporting
- Optional Adaption explanation integration

Pending or planned:

- Live Adaption API verification — Pending
- PDF extraction — Planned
- OCR processing — Planned
- User interface — Planned
- Production-scale evaluation — Planned

8. Limitations and Future Work

The current prototype processes invoice information supplied as text. It does not yet support direct PDF extraction or OCR for scanned documents.

Live Adaption API verification has not yet been completed. The current automated tests use mocked responses.

Future development may include:

- PDF document ingestion
- OCR-based scanned invoice processing
- Controlled live Adaption API verification
- A user-friendly interface
- Larger-scale testing using synthetic datasets
- Further evaluation of extraction and validation accuracy

9. Conclusion

FinDoc AI combines structured invoice extraction, deterministic financial validation, duplicate identification, evidence-based reporting and optional AI-assisted explanations.

Its modular architecture separates financial calculations from AI-generated explanations to improve transparency and reliability.

The prototype has passed 40 automated test cases in the latest recorded GitHub Actions run. Further development is required for PDF processing, OCR, live API verification and production-scale evaluation.
