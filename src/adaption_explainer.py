
"""
FinDoc AI - Adaption Explanation Module

Provides optional AI explanations for deterministic
financial validation findings.

The Python validation engine remains the source of truth.
"""

import os
import json


def explain_validation_results(invoices, results):
    """
    Explain existing validation findings using Adaption.

    Requires ADAPTION_API_KEY.
    Makes one API request for the supplied invoice results.
    """

    api_key = os.getenv("ADAPTION_API_KEY")

    if not api_key:
        raise RuntimeError(
            "ADAPTION_API_KEY is not configured."
        )

    if not isinstance(invoices, list):
        raise TypeError("Invoices must be provided as a list.")

    if not isinstance(results, list):
        raise TypeError("Results must be provided as a list.")

    if len(invoices) != len(results):
        raise ValueError(
            "Invoices and validation results must have equal length."
        )

    from adaption import Adaption

    client = Adaption(api_key=api_key)

    evidence = []

    for invoice, result in zip(invoices, results):
        evidence.append({
            "invoice_number": invoice.get("invoice_number"),
            "vendor": invoice.get("vendor"),
            "subtotal": invoice.get("subtotal"),
            "tax": invoice.get("tax"),
            "total": invoice.get("total"),
            "status": result.get("status"),
            "findings": result.get("findings", [])
        })

    prompt = (
        "Explain these financial invoice validation results "
        "in clear, simple professional language.\n\n"
        "Rules:\n"
        "1. Explain only the supplied findings and evidence.\n"
        "2. Do not invent values or additional findings.\n"
        "3. Do not change VALID or REVIEW_REQUIRED statuses.\n"
        "4. Do not declare an invoice fraudulent.\n"
        "5. Recommend human review where issues are present.\n"
        "6. If there are no findings, explain that no issues "
        "were detected by the supplied checks.\n\n"
        "Validation evidence:\n"
        + json.dumps(evidence, ensure_ascii=False, default=str)
    )

    response = client.responses.create(
        model="qwen3.5-397b",
        instructions=(
            "You are a careful financial document explanation assistant. "
            "Never replace deterministic validation or make unsupported claims."
        ),
        input=prompt
    )

    explanation = response.output_text

    if not explanation:
        raise RuntimeError(
            "Adaption returned an empty explanation."
        )

    return explanation
  
