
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
    Makes one API request when explicitly called.
    """

    if not isinstance(invoices, list):
        raise TypeError("Invoices must be provided as a list.")

    if not isinstance(results, list):
        raise TypeError("Results must be provided as a list.")

    if len(invoices) != len(results):
        raise ValueError(
            "Invoices and validation results must have equal length."
        )

    if not os.getenv("ADAPTION_API_KEY"):
        raise RuntimeError(
            "ADAPTION_API_KEY is not configured."
        )

    for invoice in invoices:
        if not isinstance(invoice, dict):
            raise TypeError("Each invoice must be a dictionary.")

    for result in results:
        if not isinstance(result, dict):
            raise TypeError("Each result must be a dictionary.")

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

    if not any(item["findings"] for item in evidence):
        return (
            "The supplied validation checks detected no issues. "
            "This does not guarantee that the invoices are error-free."
        )

    from adaption import Adaption

    client = Adaption()

    prompt = (
        "Explain these financial invoice validation results "
        "in clear, simple professional language.\n\n"
        "Rules:\n"
        "1. Explain only supplied findings and evidence.\n"
        "2. Do not invent financial values or findings.\n"
        "3. Do not change validation statuses.\n"
        "4. Do not declare an invoice fraudulent.\n"
        "5. Recommend human review where issues are present.\n"
        "6. Distinguish detected issues from assumptions.\n\n"
        "Validation evidence:\n"
        + json.dumps(evidence, ensure_ascii=False, default=str)
    )

    response = client.responses.create(
        model="qwen3.5-397b",
        instructions=(
            "You are a careful financial document explanation assistant. "
            "Explain supplied validation evidence accurately. "
            "Never replace deterministic validation or make unsupported claims."
        ),
        input=prompt
    )

    explanation = response.output_text

    if not explanation or not explanation.strip():
        raise RuntimeError(
            "Adaption returned an empty explanation."
        )

    return explanation.strip()
