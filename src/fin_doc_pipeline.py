
"""
FinDoc AI - Integrated Financial Document Pipeline
Extracts invoice data and validates financial records.
"""

from invoice_extractor import extract_invoice_data
from financial_validator import validate_invoices


def process_invoice_text(invoice_text):
    """Extract and validate one invoice."""

    extracted_invoice = extract_invoice_data(invoice_text)

    results = validate_invoices([extracted_invoice])

    return extracted_invoice, results


if __name__ == "__main__":

    sample_invoice = """
    FINANCIAL INVOICE
    Invoice Number: INV-2026-001
    Vendor: ABC Traders
    Date: 2026-12-01
    Subtotal: 1000.00
    GST: 180.00
    Grand Total: 1180.00
    """

    invoice, results = process_invoice_text(sample_invoice)

    print("FINDOC AI - INTEGRATED PIPELINE")
    print("=" * 40)

    print("\nEXTRACTED INVOICE DATA")
    for field, value in invoice.items():
        print(f"{field}: {value}")

    print("\nVALIDATION REPORT")
    for result in results:
        print(f"Status: {result['status']}")

        if result["findings"]:
            for finding in result["findings"]:
                print(f"{finding['type']}: {finding['message']}")
        else:
            print("No validation issues found.")
