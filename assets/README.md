FinDoc AI — Project Assets

This folder contains architecture documentation and supporting materials for the FinDoc AI research prototype.

Project Assets

- "architecture.md" — System architecture and end-to-end workflow.
- "README.md" — Overview of project assets.

Architecture Overview

FinDoc AI follows a modular workflow:

1. Invoice text input.
2. Invoice field extraction.
3. Structured data creation and normalization.
4. Deterministic financial validation.
5. Duplicate detection.
6. Optional Adaption AI explanation.
7. Evidence-based report generation.
8. Human review.

Supporting Documentation

The "architecture.md" file describes the system components, their responsibilities, implemented functionality, planned enhancements and information flow.

Development Status

The architecture documentation is maintained alongside the Python prototype.

Implemented capabilities include invoice text extraction, financial validation, duplicate detection, integrated processing, evidence-based reporting and optional Adaption AI explanations.

PDF ingestion, OCR and user interface development remain planned enhancements. Live Adaption API verification is pending.

Testing and Verification

The latest recorded GitHub Actions run completed successfully with 40 automated tests passed and 0 test failures.

Test breakdown:

- Adaption Explanation: 9 passed.
- Integrated Pipeline: 12 passed.
- Financial Reporting: 6 passed.
- Financial Validation: 13 passed.

Adaption integration tests use mocked responses. No live API request is made during automated testing.

Purpose

These assets support the technical explanation, reproducibility and evaluation of the FinDoc AI research prototype.
