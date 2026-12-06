
import unittest
from financial_validator import validate_invoice, validate_invoices


class TestFinancialValidator(unittest.TestCase):

    def test_valid_invoice(self):
        invoice = {
            "invoice_number": "INV-101",
            "vendor": "ABC Traders",
            "date": "2026-12-01",
            "subtotal": "1000.00",
            "tax": "180.00",
            "total": "1180.00"
        }
        self.assertEqual(validate_invoice(invoice), [])

    def test_total_mismatch(self):
        invoice = {
            "invoice_number": "INV-102",
            "vendor": "XYZ Stores",
            "date": "2026-12-02",
            "subtotal": "2000.00",
            "tax": "360.00",
            "total": "2300.00"
        }
        findings = validate_invoice(invoice)
        self.assertIn(
            "TOTAL_MISMATCH",
            [item["type"] for item in findings]
        )

    def test_missing_field(self):
        invoice = {
            "invoice_number": "INV-103",
            "vendor": "ABC Traders",
            "date": "2026-12-03",
            "subtotal": "500.00",
            "tax": "90.00"
        }
        findings = validate_invoice(invoice)
        self.assertIn(
            "MISSING_FIELD",
            [item["type"] for item in findings]
        )

    def test_duplicate_invoice(self):
        invoice = {
            "invoice_number": "INV-104",
            "vendor": "ABC Traders",
            "date": "2026-12-04",
            "subtotal": "100.00",
            "tax": "18.00",
            "total": "118.00"
        }
        results = validate_invoices([invoice, invoice])
        self.assertTrue(
            all(
                any(
                    item["type"] == "POSSIBLE_DUPLICATE"
                    for item in result["findings"]
                )
                for result in results
            )
        )


if __name__ == "__main__":
    unittest.main()
  
