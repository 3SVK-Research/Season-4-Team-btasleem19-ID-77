
"""
FinDoc AI - Invoice Data Extractor
Extracts basic financial fields from invoice text.
"""

import re


def extract_field(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
    return match.group(1).strip() if match else None


def extract_invoice_data(text):
    """Extract basic invoice information from text."""

    invoice = {
        "invoice_number": extract_field(
            r"Invoice\s*(?:Number|No\.?|#)\s*[:\-]?\s*([A-Z0-9\-\/]+)",
            text
        ),
        "vendor": extract_field(
            r"Vendor\s*[:\-]\s*(.+)",
            text
        ),
        "date": extract_field(
            r"Date\s*[:\-]\s*(\d{4}-\d{2}-\d{2})",
            text
        ),
        "subtotal": extract_field(
            r"Subtotal\s*[:\-]?\s*(?:₹|Rs\.?|INR)?\s*([\d,]+\.?\d*)",
            text
        ),
        "tax": extract_field(
            r"(?:Tax|GST)\s*[:\-]?\s*(?:₹|Rs\.?|INR)?\s*([\d,]+\.?\d*)",
            text
        ),
        "total": extract_field(
            r"(?:Grand\s+)?Total\s*[:\-]?\s*(?:₹|Rs\.?|INR)?\s*([\d,]+\.?\d*)",
            text
        )
    }

    # Remove thousands separators from amounts
    for field in ["subtotal", "tax", "total"]:
        if invoice[field] is not None:
            invoice[field] = invoice[field].replace(",", "")

    return invoice


if __name__ == "__main__":
    sample_text = """
    FINANCIAL INVOICE
    Invoice Number: INV-2026-001
    Vendor: ABC Traders
    Date: 2026-12-01
    Subtotal: 1000.00
    GST: 180.00
    Grand Total: 1180.00
    """

    extracted = extract_invoice_data(sample_text)

    print("FINDOC AI - EXTRACTED INVOICE")
    print("=" * 35)

    for field, value in extracted.items():
        print(f"{field}: {value}")
  
