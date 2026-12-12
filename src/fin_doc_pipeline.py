
"""
FinDoc AI - Integrated Financial Document Pipeline
Extracts, validates and checks multiple financial invoices.
"""

from invoice_extractor import extract_invoice_data
from financial_validator import validate_invoices


def process_invoice_texts(invoice_texts):
    """Extract and validate multiple invoices."""

    if not isinstance(invoice_texts, list):
        raise TypeError("Invoice texts must be provided as a list.")

    for index, text in enumerate(invoice_texts):
        if not isinstance(text, str):
            raise TypeError(
                f"Invoice at index {index} must be text."
            )

    extracted_invoices = [
        extract_invoice_data(text)
        for text in invoice_texts
    ]

    results = validate_invoices(extracted_invoices)

    return extracted_invoices, results


def process_invoice_text(invoice_text):
    """Process a single invoice."""

    if not isinstance(invoice_text, str):
        raise TypeError("Invoice input must be text.")

    invoices, results = process_invoice_texts([invoice_text])

    return invoices[0], results


def process_invoice_texts_with_ai(invoice_texts):
    """
    Process invoices and optionally explain validation findings
    using Adaption AI.

    This function makes an API request only when explicitly called.
    """

    from adaption_explainer import explain_validation_results

    invoices, results = process_invoice_texts(invoice_texts)

    explanation = explain_validation_results(invoices, results)

    return invoices, results, explanation


if __name__ == "__main__":

    sample_invoices = [
        """
        Invoice Number: INV-001
        Vendor: ABC Traders
        Date: 2026-12-01
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1180.00
        """,
        """
        Invoice Number: INV-002
        Vendor: XYZ Stores
        Date: 2026-12-02
        Subtotal: 2000.00
        GST: 360.00
        Grand Total: 2300.00
        """,
        """
        Invoice Number: INV-001
        Vendor: ABC Traders
        Date: 2026-12-01
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1180.00
        """
    ]

    invoices, results = process_invoice_texts(sample_invoices)

    print("FINDOC AI - MULTI-INVOICE PIPELINE")
    print("=" * 45)

    for invoice, result in zip(invoices, results):

        print("\nInvoice:", invoice["invoice_number"])
        print("Vendor:", invoice["vendor"])
        print("Subtotal:", invoice["subtotal"])
        print("Tax:", invoice["tax"])
        print("Total:", invoice["total"])

        print("Status:", result["status"])

        if result["findings"]:
            for finding in result["findings"]:
                print(
                    finding["type"] + ":",
                    finding["message"]
                )
        else:
            print("No validation issues found.")

    print("\nPIPELINE PROCESSING COMPLETED")
