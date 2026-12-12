
import unittest

from financial_report import generate_financial_report


class TestFinancialReport(unittest.TestCase):

    def test_report_header_and_footer(self):
        report = generate_financial_report([], [])

        self.assertIn("FINDOC AI - FINANCIAL VALIDATION REPORT", report)
        self.assertIn("END OF REPORT", report)

    def test_valid_invoice_report(self):
        invoices = [{
            "invoice_number": "INV-001",
            "vendor": "ABC Traders"
        }]
        results = [{
            "status": "VALID",
            "findings": []
        }]

        report = generate_financial_report(invoices, results)

        self.assertIn("Invoice: INV-001", report)
        self.assertIn("Vendor: ABC Traders", report)
        self.assertIn("Status: VALID", report)
        self.assertIn("No validation issues found.", report)

    def test_total_mismatch_evidence(self):
        invoices = [{
            "invoice_number": "INV-002",
            "vendor": "XYZ Stores",
            "subtotal": "2000.00",
            "tax": "360.00",
            "total": "2300.00"
        }]
        results = [{
            "status": "REVIEW_REQUIRED",
            "findings": [{
                "type": "TOTAL_MISMATCH",
                "message": "Expected total is 2360.00."
            }]
        }]

        report = generate_financial_report(invoices, results)

        self.assertIn("TOTAL_MISMATCH", report)
        self.assertIn("2000.00 + 360.00", report)
        self.assertIn("Document total: 2300.00", report)
        self.assertIn("Review the invoice calculation.", report)

    def test_duplicate_invoice_evidence(self):
        invoices = [{
            "invoice_number": "INV-001",
            "vendor": "ABC Traders"
        }]
        results = [{
            "status": "REVIEW_REQUIRED",
            "findings": [{
                "type": "POSSIBLE_DUPLICATE",
                "message": "Duplicate invoice detected."
            }]
        }]

        report = generate_financial_report(invoices, results)

        self.assertIn("POSSIBLE_DUPLICATE", report)
        self.assertIn("invoice number appears more than once", report)
        self.assertIn("Check the original records", report)

    def test_general_finding(self):
        invoices = [{
            "invoice_number": "INV-003",
            "vendor": "Test Vendor"
        }]
        results = [{
            "status": "REVIEW_REQUIRED",
            "findings": [{
                "type": "MISSING_FIELD",
                "message": "Invoice date is missing."
            }]
        }]

        report = generate_financial_report(invoices, results)

        self.assertIn("MISSING_FIELD", report)
        self.assertIn("Invoice date is missing.", report)
        self.assertIn("Verify the relevant invoice field manually.", report)

    def test_adaption_ai_explanation(self):
        invoices = [{
            "invoice_number": "INV-004",
            "vendor": "Demo Traders"
        }]
        results = [{
            "status": "REVIEW_REQUIRED",
            "findings": [{
                "type": "MISSING_FIELD",
                "message": "Invoice date is missing."
            }]
        }]

        explanation = (
            "The invoice date is missing. "
            "Please review the original document."
        )

        report = generate_financial_report(
            invoices,
            results,
            ai_explanation=explanation
        )

        self.assertIn("ADAPTION AI EXPLANATION", report)
        self.assertIn(explanation, report)
        self.assertIn("MISSING_FIELD", report)


if __name__ == "__main__":
    unittest.main()
