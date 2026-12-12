# FinDoc AI – System Architecture

## 1. Project Overview

FinDoc AI is a Python-based research prototype for financial invoice text extraction, validation, duplicate identification and evidence-based reporting.

The system uses deterministic Python validation as its source of truth and an optional Adaption AI module to explain existing validation findings.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    A[Invoice Text Input] --> B[Invoice Extraction]
    B --> C[Structured Invoice Data]
    C --> D[Data Validation and Normalization]
    D --> E[Financial Validation Engine]
    E --> F[Duplicate Invoice Detection]
    F --> G[Evidence-Based Report Generation]
    E --> H[Optional Adaption AI Explanation]
    H --> G
    G --> I[Financial Validation Report]
    I --> J[Human Review]
```

## 3. Architecture Components

### 3.1 Document Input

Accepts invoice information supplied as text.

Direct PDF and scanned-document input are planned future features.

### 3.2 Invoice Extraction

Extracts supported invoice fields, including:

- Invoice number
- Vendor name
- Invoice date
- Subtotal
- Tax
- Total amount

### 3.3 Data Validation and Normalization

Prepares extracted invoice values for financial checks and verifies supported data types and formats.

### 3.4 Financial Validation Engine

Performs deterministic checks for:

- Missing required fields
- Invalid numerical values
- Negative financial amounts
- Invalid dates
- Subtotal, tax and total inconsistencies

### 3.5 Duplicate Detection

Checks invoice numbers across multiple processed invoices and identifies possible duplicate records for human review.

A duplicate match is not proof of fraud.

### 3.6 Optional Adaption AI Explanation

The optional AI module explains supplied validation findings using the Adaption platform.

It must not invent financial values, change deterministic validation statuses or independently declare an invoice fraudulent.

Live Adaption API verification remains pending.

### 3.7 Financial Reporting

Generates a readable report containing extracted invoice information, validation results, calculation evidence and optional AI explanations.

### 3.8 Human Review

The generated report supports human review. FinDoc AI is a research prototype and does not replace professional financial auditing.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Python standard library | Extraction, validation and reporting |
| Adaption SDK | Optional AI explanations |
| GitHub | Version control |
| GitHub Actions | Automated testing |
| Python unittest | Unit and integration tests |

## 5. Testing and Verification

The latest recorded GitHub Actions run completed successfully with 40 automated tests and no test failures.

### 5.1 Latest Test Breakdown

| Test Module | Tests Passed |
|---|---:|
| Adaption Explanation | 9 |
| Integrated Pipeline | 12 |
| Financial Reporting | 6 |
| Financial Validation | 13 |
| **Total** | **40** |

### 5.2 Testing Environment

- Python version: 3.11
- Workflow: FinDoc AI Python Tests
- Test framework: Python unittest
- Execution: GitHub Actions
- Test command: `python -m unittest discover -v`

### 5.3 Testing Coverage

Testing covers input validation, financial calculations, date checks, duplicate detection, integrated processing, report generation and optional AI explanation behavior.

Adaption integration tests use mocked responses. No live Adaption API request is made during automated testing.

These results demonstrate prototype-level software testing, not production-level financial accuracy.

## 6. Security and Reliability

- API keys are stored in GitHub repository secrets.
- API credentials are not included in source code.
- Deterministic Python validation remains authoritative.
- AI explanations are limited to supplied findings.
- Synthetic or non-confidential invoice data should be used for demonstrations.
- Human review is required before financial decisions.

## 7. Current Implementation Status

| Component | Status |
|---|---|
| Invoice text extraction | Implemented |
| Financial validation | Implemented |
| Duplicate detection | Implemented |
| Integrated processing pipeline | Implemented |
| Evidence-based reporting | Implemented |
| Optional Adaption explanation | Integrated |
| Live Adaption API verification | Pending |
| PDF extraction | Planned |
| OCR processing | Planned |
| User interface | Planned |

## 8. Conclusion

FinDoc AI combines structured invoice extraction, deterministic financial validation, duplicate identification, evidence-based reporting and optional AI-assisted explanations.

Its modular architecture separates financial calculations from AI-generated explanations to improve transparency and reliability.

The prototype has passed 40 automated test cases in the latest recorded GitHub Actions run. Further development is required for PDF processing, OCR, live API verification and production-scale evaluation.
