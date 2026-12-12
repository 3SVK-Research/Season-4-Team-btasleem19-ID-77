FinDoc AI: An Intelligent Agent for Financial Document Analysis, Validation and Evidence-Based Reporting

Project: National Research & Cloud Innovation Challenge – Season 4
Organization: 3SVK
Team Name: btasleem19
Team ID: 77
Team Leader: Tasleem Begum
Repository: 3SVK-Research/Season-4-Team-btasleem19-ID-77

1. Abstract

Financial documents such as invoices, receipts and financial statements contain important information used in accounting, auditing and financial decision-making. Manual processing of these documents can be time-consuming and may lead to duplicate entries, calculation errors and inconsistent financial records.

FinDoc AI is a Python-based research prototype designed to extract financial information from invoice text, validate numerical values, identify duplicate invoice records and generate evidence-based financial reports.

The prototype combines structured data extraction, deterministic financial validation and optional AI-assisted explanations using the Adaption platform. Its validation engine remains the source of truth, while the AI component explains supplied findings without independently changing validation results.

The current implementation includes an integrated invoice-processing pipeline, financial validation, duplicate detection, report generation and optional Adaption explanation functionality. Automated testing through GitHub Actions has verified 40 test cases with no failures. The Adaption integration tests use mocked responses; live API verification remains pending.

2. Introduction

Organizations process large numbers of financial documents every day. These documents may contain vendor information, invoice numbers, transaction dates, taxes, quantities and payment totals.

Traditional manual review requires considerable time and attention. Errors such as repeated invoices, incorrect totals and inconsistent tax calculations may remain undetected.

FinDoc AI aims to simplify this process through a structured workflow that converts invoice text into financial records and performs automated checks.

The project combines financial knowledge, Python programming, data processing and artificial intelligence to demonstrate a practical financial document verification solution.

3. Problem Statement

Financial document analysis is often dependent on manual data entry and verification. This creates several challenges:

- Time-consuming extraction of financial information.
- Duplicate invoice identification.
- Incorrect subtotal, tax and total calculations.
- Inconsistent financial figures.
- Difficulty understanding why a financial record was flagged.
- Limited transparency in automated financial analysis.

There is a need for an accessible system that combines automated extraction, financial validation and understandable reporting.

4. Project Objectives

The main objectives of FinDoc AI are:

1. Extract important financial information from supported invoice text.
2. Convert extracted information into structured records.
3. Identify duplicate invoice records.
4. Validate subtotal, tax and total calculations.
5. Detect missing, invalid or inconsistent financial values.
6. Generate understandable financial validation reports.
7. Provide evidence for detected findings.
8. Explore AI-assisted explanations without replacing deterministic validation.
9. Evaluate the prototype using automated test cases.

5. Proposed Solution

FinDoc AI uses a modular workflow with four main stages.

5.1 Document Input

The current prototype accepts invoice information as text. Direct PDF and scanned-document ingestion are planned future extensions.

5.2 Information Extraction

The extraction module identifies available fields such as invoice number, vendor name, date, subtotal, tax and total amount.

The extracted information is organized into structured Python records for further processing.

5.3 Financial Validation

The validation engine applies mathematical and logical checks to identify missing fields, invalid amounts, inconsistent totals and possible duplicate invoices.

5.4 Report Generation and AI Explanation

The reporting module generates readable financial validation reports containing extracted values, detected findings and supporting calculation evidence.

An optional Adaption AI module can explain existing validation findings in clear language. The AI explanation does not replace or modify the deterministic validation results.

6. Key Features

6.1 Financial Data Extraction

The current text extraction module identifies supported fields including:

- Invoice number.
- Vendor or supplier name.
- Invoice date.
- Subtotal.
- Tax amount.
- Final invoice total.

Additional fields such as due date, quantity and unit price may be incorporated in future versions.

6.2 Financial Error and Duplicate Detection

The validation engine checks:

- Missing or invalid required fields.
- Invalid numerical values.
- Negative financial amounts.
- Invalid date formats and calendar dates.
- Differences between calculated and stated totals.
- Duplicate invoice numbers when multiple invoices are processed.

A matching invoice number is treated as a possible duplicate requiring review, not proof of fraud.

6.3 Evidence-Based Financial Reporting

The reporting component:

- Summarizes extracted invoice information.
- Highlights identified discrepancies.
- Displays validation findings and calculation evidence.
- Provides recommended human-review actions.
- Supports optional inclusion of Adaption AI explanations.

6.4 Optional Adaption AI Explanation

The optional AI module receives structured invoice information and deterministic validation findings.

It is designed to explain supplied evidence without inventing financial values, changing validation statuses or declaring an invoice fraudulent.

The AI component is optional and is called only through the explicitly selected AI-enabled processing function.

7. System Architecture

The proposed architecture consists of six logical components.

7.1 Document Input Layer

Receives invoice text supplied to the processing pipeline.

7.2 Extraction Layer

Identifies supported invoice fields using Python text-processing techniques.

7.3 Data Normalization Layer

Prepares extracted values for consistent validation, including numerical amounts and dates.

7.4 Financial Validation Engine

Performs required-field checks, arithmetic validation, duplicate detection and input validation.

7.5 AI Explanation Layer

Optionally uses Adaption to explain supplied validation findings. Deterministic Python validation remains authoritative.

7.6 Reporting Layer

Generates structured financial reports containing extracted information, validation results, evidence and optional AI explanations.

Direct PDF ingestion and OCR are not yet part of the implemented architecture.

8. Methodology

The project follows a modular software development and testing approach:

1. Define the financial document verification problem.
2. Prepare non-confidential sample invoice text.
3. Extract relevant invoice fields.
4. Convert extracted values into structured records.
5. Apply financial validation rules.
6. Compare multiple records for possible duplicates.
7. Generate evidence-based financial reports.
8. Integrate optional AI explanations.
9. Create automated unit tests for the individual modules and integrated pipeline.
10. Execute tests through GitHub Actions.
11. Document implementation results, limitations and future improvements.

The implementation uses deterministic validation for financial checks and mocked Adaption responses for automated integration testing.

9. Financial Validation Logic

The prototype uses rule-based validation to check financial consistency.

Basic total validation:

Calculated Total = Subtotal + Tax Amount

Difference calculation:

Difference = Stated Total − Calculated Total

If the difference exceeds the configured tolerance, the invoice is flagged for review.

The validation process also checks required fields, numerical values, negative amounts and date validity.

Duplicate detection:

Invoice records are compared using invoice identifiers, with normalization to account for differences in letter case and surrounding whitespace.

A detected match is identified as a possible duplicate and requires human verification.

The validation engine does not independently determine fraud or misconduct.

10. Technology and Tools

The implemented technology includes:

Component| Technology
Programming language| Python 3.11
Text extraction| Python regular expressions
Financial calculations| Decimal arithmetic
AI explanation integration| Adaption Python SDK
Automated testing| Python unittest and mocking
Continuous integration| GitHub Actions
Version control| GitHub
Documentation| Markdown

Potential future technologies include PDF extraction libraries, OCR tools, Pandas, SQLite, Plotly and Streamlit. These are not claimed as implemented components of the current prototype.

11. Evaluation Framework and Test Results

The project uses automated test cases to verify the behavior of individual modules and their integration.

11.1 Extraction and Input Validation

Tests examine invoice field extraction and handling of invalid input types and records.

11.2 Financial Validation

Tests verify required fields, date validity, numerical values, arithmetic consistency and duplicate detection.

11.3 Integrated Processing

Tests verify the processing of single and multiple invoice text records and the integration of processing results with financial reports.

11.4 AI Explanation Integration

Tests use a mocked Adaption client to verify input handling, explanation responses, missing API key behavior and error handling.

These tests do not require live Adaption API requests.

11.5 Latest Automated Test Results

The latest verified GitHub Actions run completed with the following results:

Test Module| Tests Passed| Failed
Adaption Explanation| 9| 0
Integrated Pipeline| 12| 0
Financial Reporting| 6| 0
Financial Validation| 13| 0
Total| 40| 0

Execution details:

- Platform: GitHub Actions.
- Python version: 3.11.
- Workflow: FinDoc AI Python Tests.
- Workflow run: #40.
- Command: "python -m unittest discover -v".
- Result: 40 tests passed, 0 failed.

The results demonstrate successful execution of the tested prototype functionality. They do not establish production-level accuracy, extraction performance or successful live Adaption API operation.

Extraction accuracy, duplicate detection precision and other performance metrics will require a separately designed evaluation using manually verified reference data.

12. Responsible AI, Security and Limitations

FinDoc AI is designed as a financial review support system, not as a replacement for professional accounting, auditing or compliance decisions.

Important limitations include:

- Current extraction is based on invoice text rather than direct PDF ingestion.
- OCR and scanned-document processing are not implemented.
- Different invoice layouts may require additional extraction rules.
- Automated checks may produce false positives.
- The optional Adaption integration has been tested with mocked responses; live API verification is pending.
- Automated unit tests do not establish production-level accuracy.

The project uses non-confidential sample invoice data for development and testing.

The Adaption API key is stored as a GitHub repository secret rather than being embedded in source code. Sensitive financial information should not be uploaded without appropriate authorization and security controls.

Human review remains essential before important financial decisions are made.

13. Current Outcomes

The current implementation demonstrates:

- Extraction of supported invoice fields from text.
- Structured processing of multiple invoice records.
- Deterministic financial validation.
- Detection of possible duplicate invoices.
- Evidence-based financial report generation.
- Optional Adaption AI explanations of supplied findings.
- Automated testing through GitHub Actions.

The latest verified automated test run recorded 40 passing tests and no failures.

These outcomes demonstrate prototype functionality, not measured improvements in real-world accounting accuracy or processing speed.

14. Future Scope

Future development may include:

- Direct PDF financial document ingestion.
- OCR for scanned and image-based invoices.
- Support for additional invoice formats.
- Multilingual financial document processing.
- Multiple currency support.
- Larger and more diverse evaluation datasets.
- Advanced anomaly detection.
- Secure document storage.
- Accounting software integration.
- Automated financial reconciliation.
- Improved explainability and audit trails.
- User interface development.

Live Adaption API verification using synthetic invoice data is also planned.

15. Conclusion

FinDoc AI demonstrates a practical approach to financial invoice analysis through structured text extraction, deterministic financial validation, duplicate detection and evidence-based reporting.

The prototype also includes optional Adaption AI explanations designed to make existing validation findings easier to understand without replacing the underlying financial checks.

The implementation has been organized into modular Python components and verified through 40 automated tests in GitHub Actions.

Although PDF ingestion, OCR, live AI API verification and broader performance evaluation remain future work, the current prototype establishes a foundation for further research and development in AI-assisted financial document analysis.

16. Project Development Status

Current stage: Working Python prototype with automated testing and optional AI explanation integration.

Implemented

- Invoice field extraction from text.
- Financial validation and arithmetic checks.
- Required-field, date and numerical input validation.
- Duplicate invoice detection.
- Integrated single and multiple invoice processing.
- Evidence-based financial report generation.
- Optional Adaption AI explanation module.
- Optional AI explanation integration into the processing pipeline and reports.
- Automated unit tests using Python unittest and mocked Adaption responses.
- GitHub Actions continuous integration.

Verified

- GitHub Actions workflow: FinDoc AI Python Tests.
- Latest verified run: #40.
- Automated tests passed: 40.
- Automated tests failed: 0.
- Python version: 3.11.

Pending Development and Verification

- Live Adaption API request verification.
- Direct PDF extraction.
- OCR and scanned-document processing.
- Expanded evaluation using manually verified financial reference data.
- Production-scale testing and performance measurement.

The current implementation is a research prototype and is not intended to replace professional financial review.

End of Research Paper
