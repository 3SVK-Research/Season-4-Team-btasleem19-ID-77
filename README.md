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

Repository Structure & Submission Requirements

All project components are maintained inside this repository:

- "paper.md" — Technical write-up and research paper.
- "src/" — Python source code, implementation scripts and automated tests.
- "assets/" — Architecture diagrams and project documentation.
- ".github/workflows/" — Automated testing workflow.

Development and Testing Status

- Core Python prototype implemented.
- Invoice extraction, validation and reporting modules connected.
- Optional Adaption AI explanation module implemented and tested using mocked responses.
- 40 automated tests passed; 0 failed.
- Latest verified GitHub Actions workflow: FinDoc AI Python Tests — Run #40.
- Python version: 3.11.
- Live Adaption API verification is pending.
- PDF ingestion and OCR remain future development tasks.

Current Project Scope and Limitations

The current prototype processes invoice text and uses transparent financial validation rules. AI explanations describe supplied validation findings and do not replace deterministic checks.

Automated tests verify the integration using a mocked Adaption client; they do not confirm a successful live API request.

The prototype is intended for research and development, not production financial auditing. Human review is required before acting on flagged results.

Team Commitment

This repository serves as the central workspace for the project's research paper, source code, documentation and implementation progress.
