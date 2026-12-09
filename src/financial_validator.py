
"""
FinDoc AI - Financial Validation Engine

Checks invoice fields, dates, financial amounts,
arithmetic consistency and duplicate records.
"""

import re
from datetime import date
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

AMOUNT_FIELDS = ["subtotal", "tax", "total"]


def is_missing(value):
    """Check whether a required value is missing or blank."""
    return value is None or (
        isinstance(value, str) and not value.strip()
    )


def to_decimal(value):
    """Convert a value safely into a finite Decimal."""
    try:
        number = Decimal(str(value).strip())

        if not number.is_finite():
            return None

        return number

    except (InvalidOperation, ValueError, TypeError):
        return None


def validate_date(value):
    """Check whether a date follows the YYYY-MM-DD format."""
    if not isinstance(value, str):
        return False

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value.strip()):
        return False

    try:
        date.fromisoformat(value.strip())
        return True
    except ValueError:
        return False


def validate_invoice(invoice):
    """Validate one invoice and return its findings."""
    findings = []

    if not isinstance(invoice, dict):
        return [{
            "type": "INVALID_RECORD",
            "field": None,
            "message": "Invoice record must be a dictionary."
        }]

    for field in REQUIRED_FIELDS:
        if is_missing(invoice.get(field)):
            findings.append({
                "type": "MISSING_FIELD",
                "field": field,
                "message": f"Missing required field: {field}"
            })

    invoice_date = invoice.get("date")

    if not is_missing(invoice_date) and not validate_date(invoice_date):
        findings.append({
            "type": "INVALID_DATE",
            "field": "date",
            "message": "Date must be a valid date in YYYY-MM-DD format."
        })

    amounts = {}

    for field in AMOUNT_FIELDS:
        raw_value = invoice.get(field)

        if is_missing(raw_value):
            amounts[field] = None
            continue

        value = to_decimal(raw_value)
        amounts[field] = value

        if value is None:
            findings.append({
                "type": "INVALID_NUMBER",
                "field": field,
                "message": f"Invalid or non-finite number: {field}"
            })

        elif value < 0:
            findings.append({
                "type": "NEGATIVE_VALUE",
                "field": field,
                "message": f"Negative amount found: {field}"
            })

    subtotal = amounts["subtotal"]
    tax = amounts["tax"]
    total = amounts["total"]

    if all(value is not None for value in [subtotal, tax, total]):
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
    if not isinstance(invoices, list):
        raise TypeError("Invoices must be provided as a list.")

    results = []

    invoice_numbers = [
        str(invoice.get("invoice_number")).strip().lower()
        for invoice in invoices
        if isinstance(invoice, dict)
        and not is_missing(invoice.get("invoice_number"))
    ]

    counts = Counter(invoice_numbers)

    for index, invoice in enumerate(invoices, start=1):
        findings = validate_invoice(invoice)

        if isinstance(invoice, dict):
            raw_number = invoice.get("invoice_number")
            invoice_number = (
                str(raw_number).strip().lower()
                if not is_missing(raw_number)
                else ""
            )

            if invoice_number and counts[invoice_number] > 1:
                findings.append({
                    "type": "POSSIBLE_DUPLICATE",
                    "field": "invoice_number",
                    "message": (
                        f"Invoice number {invoice_number} "
                        "appears more than once"
                    )
                })

            result_number = raw_number
            result_vendor = invoice.get("vendor")

        else:
            result_number = None
            result_vendor = None

        results.append({
            "record_number": index,
            "invoice_number": result_number,
            "vendor": result_vendor,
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
        }
    ]

    for result in validate_invoices(sample_invoices):
        print(result)
