
"""
FinDoc AI - Invoice Data Extractor

Extracts basic financial fields from invoice text.
Supports Indian currency formats and structured invoice labels.
"""

import re


def extract_field(pattern, text):
    """Extract the first matching field from invoice text."""
    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.MULTILINE
    )
    return match.group(1).strip() if match else None


def extract_invoice_data(text):
    """
    Extract invoice number, vendor, date, subtotal, tax and total.

    Args:
        text (str): Raw invoice text.

    Returns:
        dict: Extracted invoice fields.
    """
    if not isinstance(text, str):
        raise TypeError("Invoice text must be a string.")

    amount_pattern = (
        r"([+-]?(?:\d{1,3}(?:,\d{2,3})+|\d+)(?:\.\d+)?)"
    )
    currency_pattern = r"(?:₹|Rs\.?|INR)?\s*"

    invoice = {
        "invoice_number": extract_field(
            r"^\s*Invoice\s*(?:Number|No\.?|#)"
            r"\s*[:\-]?\s*([A-Z0-9\-\/]+)",
            text
        ),

        "vendor": extract_field(
            r"^\s*Vendor\s*[:\-]\s*([^\r\n]+)",
            text
        ),

        "date": extract_field(
            r"^\s*Date\s*[:\-]\s*(\d{4}-\d{2}-\d{2})",
            text
        ),

        "subtotal": extract_field(
            r"^\s*Subtotal\b\s*[:\-]?\s*"
            + currency_pattern + amount_pattern,
            text
        ),

        "tax": extract_field(
            r"^\s*(?:Tax|GST)\b\s*[:\-]?\s*"
            + currency_pattern + amount_pattern,
            text
        ),

        "total": extract_field(
            r"^\s*(?:Grand\s+)?Total\b\s*[:\-]?\s*"
            + currency_pattern + amount_pattern,
            text
        )
    }

    # Normalize financial amounts by removing grouping commas.
    for field in ("subtotal", "tax", "total"):
        if invoice[field] is not None:
            invoice[field] = invoice[field].replace(",", "")

    return invoice


if __name__ == "__main__":
    sample_text = """
    FINANCIAL INVOICE
    Invoice Number: INV-2026-001
    Vendor: ABC Traders
    Date: 2026-12-01
    Subtotal: Rs. 1,000.00
    GST: ₹180.00
    Grand Total: INR 1,180.00
    """

    extracted = extract_invoice_data(sample_text)

    print("FINDOC AI - EXTRACTED INVOICE")
    print("=" * 35)

    for field, value in extracted.items():
        print(f"{field}: {value}")
