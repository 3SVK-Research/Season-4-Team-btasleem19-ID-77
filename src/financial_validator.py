
"""
FinDoc AI - Financial Validation Engine
Checks invoice fields, arithmetic, tax and duplicate records.
"""

from decimal import Decimal, InvalidOperation
from collections import Counter


REQUIRED_FIELDS = [
    "invoice_number",
    "vendor",
    "date",
    "subtotal",
    "tax",
    "total"
]


def to_decimal(value):
    """Convert a value safely into Decimal."""
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None


def validate_invoice(invoice):
    """Validate one invoice and return its findings."""
    findings = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if invoice.get(field) in (None, ""):
            findings.append({
                "type": "MISSING_FIELD",
                "field": field,
                "message": f"Missing required field: {field}"
            })

    subtotal = to_decimal(invoice.get("subtotal"))
    tax = to_decimal(invoice.get("tax"))
    total = to_decimal(invoice.get("total"))

    # Check numeric values
    for field, value in [
        ("subtotal", subtotal),
        ("tax", tax),
        ("total", total)
    ]:
        if value is None:
            findings.append({
                "type": "INVALID_NUMBER",
                "field": field,
                "message": f"Invalid numeric value: {field}"
            })

    # Check negative values
    for field, value in [
        ("subtotal", subtotal),
        ("tax", tax),
        ("total", total)
    ]:
        if value is not None and value < 0:
            findings.append({
                "type": "NEGATIVE_VALUE",
                "field": field,
                "message": f"Negative amount found: {field}"
            })

    # Check arithmetic consistency
    if subtotal is not None and tax is not None and total is not None:
        expected_total = subtotal + tax

        if abs(expected_total - total) > Decimal("0.01"):
            findings.append({
                "type": "TOTAL_MISMATCH",
                "field": "total",
                "message": (
                    f"Expected {expected_total}, "
                    f"but document shows {total}"
                )
            })

    return findings


def validate_invoices(invoices):
    """Validate invoices and detect duplicate invoice numbers."""
    results = []

    invoice_numbers = [
        str(invoice.get("invoice_number", "")).strip().lower()
        for invoice in invoices
        if invoice.get("invoice_number")
    ]

    counts = Counter(invoice_numbers)

    for index, invoice in enumerate(invoices, start=1):
        findings = validate_invoice(invoice)

        invoice_number = str(
            invoice.get("invoice_number", "")
        ).strip().lower()

        if invoice_number and counts[invoice_number] > 1:
            findings.append({
                "type": "POSSIBLE_DUPLICATE",
                "field": "invoice_number",
                "message": (
                    f"Invoice number {invoice_number} "
                    "appears more than once"
                )
            })

        results.append({
            "record_number": index,
            "invoice_number": invoice.get("invoice_number"),
            "vendor": invoice.get("vendor"),
            "status": "REVIEW_REQUIRED" if findings else "VALID",
            "findings": findings
        })

    return results


if __name__ == "__main__":
    sample_invoices = [
        {
            "invoice_number": "INV-001",
            "vendor": "ABC Traders",
            "date": "2026-12-01",
            "subtotal": "1000.00",
            "tax": "180.00",
            "total": "1180.00"
        },
        {
            "invoice_number": "INV-002",
            "vendor": "XYZ Stores",
            "date": "2026-12-02",
            "subtotal": "2000.00",
            "tax": "360.00",
            "total": "2300.00"
        },
        {
            "invoice_number": "INV-001",
            "vendor": "ABC Traders",
            "date": "2026-12-01",
            "subtotal": "1000.00",
            "tax": "180.00",
            "total": "1180.00"
        }
    ]

    for result in validate_invoices(sample_invoices):
        print(result)
