
# FinDoc AI — System Architecture

## Overview

FinDoc AI is designed to transform financial documents into structured, validated and traceable financial reports.

## System Workflow

```mermaid
flowchart TD
    A["Financial Document Input<br/>PDF, CSV, XLSX"] --> B["Document Processing"]
    B --> C["Data Extraction<br/>Invoice number, vendor, date, amounts"]
    C --> D["Data Normalization<br/>Standardized financial records"]
    D --> E["Financial Validation Engine"]
    E --> F["Duplicate Detection"]
    E --> G["Arithmetic Validation"]
    E --> H["Tax and Field Checks"]
    F --> I["Findings and Evidence Layer"]
    G --> I
    H --> I
    I --> J["AI-Assisted Explanation"]
    J --> K["Financial Analysis Report"]
    K --> L["Human Review and Verification"]
```

## Architecture Components

1. **Document Input:** Accepts supported financial documents.
2. **Document Processing:** Reads and prepares document content.
3. **Data Extraction:** Identifies key financial fields.
4. **Data Normalization:** Converts extracted values into consistent records.
5. **Financial Validation Engine:** Runs mathematical and logical checks.
6. **Duplicate Detection:** Identifies potentially repeated invoice records.
7. **Findings and Evidence Layer:** Retains detected issues and their source references.
8. **AI-Assisted Explanation:** Explains validation findings in understandable language.
9. **Financial Analysis Report:** Presents results and exceptions.
10. **Human Review:** Allows a person to verify findings before decisions are made.

## Design Principles

- Accuracy through deterministic financial calculations.
- Transparency through source-linked evidence.
- Human oversight for important financial decisions.
- Responsible use of AI.
- Protection of confidential financial information.

## Development Status

This diagram represents the proposed architecture. Individual components will be implemented and tested before being described as completed features.
