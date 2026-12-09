FinDoc AI — Project Assets

This folder contains architecture documentation and supporting materials for the FinDoc AI project.

Project Assets

- "architecture.md" — System architecture and end-to-end workflow.
- "README.md" — Overview of project assets.

Architecture Overview

FinDoc AI follows a modular workflow:

1. Invoice text input.
2. Invoice field extraction.
3. Structured data creation.
4. Financial validation.
5. Duplicate detection.
6. Evidence-based report generation.
7. Human review.

Supporting Documentation

The "architecture.md" file describes the system components, their responsibilities, implemented functionality, planned enhancements and the flow of information between modules.

Development Status

The architecture documentation is maintained alongside the Python prototype.

PDF ingestion, OCR and AI-assisted analysis are planned enhancements and are not yet implemented.

The current Python prototype has 37 automated tests passing and 0 failures in GitHub Actions workflow run #26.

Test breakdown:

- Financial Validator: 15 passed.
- Invoice Extractor: 8 passed.
- Integrated Pipeline: 9 passed.
- Financial Reporting: 5 passed.

Purpose

These assets support the technical explanation, reproducibility and evaluation of the FinDoc AI research prototype.
