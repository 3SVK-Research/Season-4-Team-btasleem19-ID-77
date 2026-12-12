🚀 3SVK Season 4 Workspace — Team btasleem19

Welcome to the official project repository for Team btasleem19 in the 3SVK National Research & Cloud Innovation Challenge Season 4.

Team Roster & Details

- Team Name / ID: btasleem19 (ID: 77)
- Team Leader: Tasleem Begum
- Institution: SD Signodia College of Arts and Commerce PG Centre, Osmania University
- GitHub Profile: "Tasleem-glitch" (https://github.com/Tasleem-glitch)

Project Information

Project Title: FinDoc AI — Intelligent Financial Document Analysis, Validation and Evidence-Based Reporting

FinDoc AI is a Python-based research prototype designed to extract invoice information from text, validate financial calculations, detect duplicate invoices and generate evidence-based financial reports. It also includes optional Adaption AI-assisted explanations of existing validation findings.

Key Features

- Invoice field extraction from text.
- Financial calculation and required-field validation.
- Date format and calendar-date validation.
- Duplicate invoice detection.
- Evidence-based financial validation reports.
- Optional Adaption AI explanations of validation findings.
- Integration of AI explanations into financial reports.
- Deterministic Python validation remains the source of truth.
- Automated Python testing through GitHub Actions.

Repository Structure

- "paper.md" — Technical write-up and research paper.
- "src/" — Python source code, implementation scripts and automated tests.
- "assets/" — Architecture diagrams and project documentation.
- ".github/workflows/" — Automated testing and manually triggered live Adaption verification workflows.

Development and Testing Status

- Core Python prototype implemented.
- Invoice extraction, validation and reporting modules connected.
- Optional Adaption AI explanation module implemented.
- 40 automated tests passed; 0 failed in the latest verified Python test run.
- Python version: 3.11.
- Live Adaption API integration successfully verified using a controlled synthetic invoice.
- GitHub Actions live verification workflow completed successfully (Run #1, 44 seconds).
- The live test detected a total mismatch: expected 1180.00, while the invoice showed 1100.00.
- Adaption returned an AI explanation of the existing validation findings, which was included in the final financial report.

Current Project Scope and Limitations

The current prototype processes invoice text and uses transparent financial validation rules. AI explanations describe supplied validation findings and do not replace deterministic checks.

Automated unit tests use mocked Adaption responses. The separate controlled live test confirms that an actual Adaption API request succeeded.

PDF ingestion and OCR remain future development tasks. The prototype is intended for research and development, not production financial auditing. Human review is required before acting on flagged results.

Team Commitment

This repository serves as the central workspace for the project's research paper, source code, documentation and implementation progress.
