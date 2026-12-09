FinDoc AI — System Architecture

1. Overview

FinDoc AI is a Python-based research prototype for extracting invoice information from text, validating financial calculations, detecting duplicate invoices and generating evidence-based validation reports.

The architecture separates implemented functionality from planned enhancements.

2. Current Implemented Workflow

The following diagram represents the current Python prototype:

flowchart TD
    A["Invoice Text Input"] --> B["Invoice Field Extraction"]
    B --> C["Structured Invoice Records"]
    C --> D["Financial Validation"]
    D --> E["Duplicate Detection"]
    E --> F["Findings and Calculation Evidence"]
    F --> G["Financial Validation Report"]
    G --> H["Human Review"]

3. Implemented Architecture Components

1. Invoice Text Input: Accepts invoice content as text.
2. Invoice Field Extraction: Uses Python regular expressions to extract invoice number, vendor, date, subtotal, tax and total.
3. Structured Invoice Records: Organizes extracted fields into consistent Python records.
4. Financial Validation Engine: Uses Decimal arithmetic to validate required fields, numeric values and invoice totals.
5. Duplicate Detection: Identifies repeated invoice numbers across processed records.
6. Findings and Calculation Evidence: Records validation findings and supporting calculation details.
7. Financial Validation Report: Generates readable reports with findings and recommended review actions.
8. Human Review: Requires human verification before financial decisions are made.

4. Planned Architecture Enhancements

The following components are proposed for future development and are not yet implemented:

- PDF and DOCX document ingestion.
- OCR for scanned invoices.
- Source-linked evidence with document page and field references.
- AI-assisted explanations of financial findings.
- Advanced financial anomaly analysis.
- Interactive financial reporting interface.

5. Design Principles

- Accuracy: Use deterministic financial calculations.
- Transparency: Show validation findings and calculation evidence.
- Traceability: Maintain clear relationships between extracted records and validation results.
- Human Oversight: Require review of flagged financial records.
- Responsible AI: Keep AI explanations separate from verified calculation results.
- Privacy: Use synthetic sample invoices during development and avoid exposing confidential financial information.

6. Technology

- Python 3.11
- Regular expressions
- Decimal arithmetic
- Python standard library
- Unittest
- GitHub Actions

7. Testing and Verification

The current implementation has 23 automated tests passing and 0 failures in GitHub Actions workflow run #9.

Testing covers invoice extraction, financial validation, duplicate detection, pipeline integration and report generation.

8. Development Status

Current status: Working Python prototype with automated tests.

The architecture will be updated as additional components are implemented and verified. Planned enhancements must not be considered completed features until they have been developed and tested.
