
"""
FinDoc AI - Evidence-Based Financial Reporting
Creates transparent reports from invoice validation results.
"""


def generate_financial_report(invoices, results, ai_explanation=None):
    """Generate a readable report with findings and evidence."""

    report = []
    report.append("FINDOC AI - FINANCIAL VALIDATION REPORT")
    report.append("=" * 45)

    for invoice, result in zip(invoices, results):
        report.append("")
        report.append("Invoice: " + str(invoice.get("invoice_number", "Missing")))
        report.append("Vendor: " + str(invoice.get("vendor", "Missing")))
        report.append("Status: " + result.get("status", "UNKNOWN"))

        findings = result.get("findings", [])

        if not findings:
            report.append("Findings: No validation issues found.")
            continue

        report.append("Findings:")

        for finding in findings:
            finding_type = finding.get("type", "GENERAL")
            message = finding.get("message", "No explanation available.")

            report.append("- " + finding_type + ": " + message)

            if finding_type == "TOTAL_MISMATCH":
                subtotal = invoice.get("subtotal")
                tax = invoice.get("tax")
                actual = invoice.get("total")

                report.append(
                    "  Evidence: Subtotal + Tax = "
                    + str(subtotal) + " + " + str(tax)
                )
                report.append("  Document total: " + str(actual))
                report.append(
                    "  Action: Review the invoice calculation."
                )

            elif finding_type == "POSSIBLE_DUPLICATE":
                report.append(
                    "  Evidence: The invoice number appears more than once."
                )
                report.append(
                    "  Action: Check the original records before processing."
                )

            else:
                report.append(
                    "  Action: Verify the relevant invoice field manually."
                )

    if ai_explanation:
        report.append("")
        report.append("ADAPTION AI EXPLANATION")
        report.append("-" * 30)
        report.append(str(ai_explanation))

    report.append("")
    report.append("=" * 45)
    report.append("END OF REPORT")

    return "\n".join(report)


if __name__ == "__main__":
    sample_invoices = [
        {
            "invoice_number": "INV-001",
            "vendor": "ABC Traders",
            "subtotal": "1000.00",
            "tax": "180.00",
            "total": "1180.00"
        },
        {
            "invoice_number": "INV-002",
            "vendor": "XYZ Stores",
            "subtotal": "2000.00",
            "tax": "360.00",
            "total": "2300.00"
        }
    ]

    sample_results = [
        {"status": "VALID", "findings": []},
        {
            "status": "REVIEW_REQUIRED",
            "findings": [
                {
                    "type": "TOTAL_MISMATCH",
                    "message": "Expected total is 2360.00, but document shows 2300.00."
                }
            ]
        }
    ]

    print(generate_financial_report(sample_invoices, sample_results))
