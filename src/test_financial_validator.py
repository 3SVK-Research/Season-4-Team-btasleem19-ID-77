import unittest
from financial_validator import validate_invoice, validate_invoices


class TestFinancialValidator(unittest.TestCase):

    def valid_invoice(self):
        return {
            "invoice_number": "INV-101",
            "vendor": "ABC Traders",
            "date": "2026-12-01",
            "subtotal": "1000.00",
            "tax": "180.00",
            "total": "1180.00"
        }

    def finding_types(self, findings):
        return [item["type"] for item in findings]

    def test_valid_invoice(self):
        self.assertEqual(
            validate_invoice(self.valid_invoice()), []
        )

    def test_total_mismatch(self):
        invoice = self.valid_invoice()
        invoice["total"] = "1100.00"

        findings = validate_invoice(invoice)

        self.assertIn("TOTAL_MISMATCH", self.finding_types(findings))

    def test_missing_field(self):
        invoice = self.valid_invoice()
        del invoice["total"]

        findings = validate_invoice(invoice)

        self.assertIn("MISSING_FIELD", self.finding_types(findings))

    def test_duplicate_invoice(self):
        invoice = self.valid_invoice()
        results = validate_invoices([invoice, invoice.copy()])

        for result in results:
            self.assertIn(
                "POSSIBLE_DUPLICATE",
                self.finding_types(result["findings"])
            )

    def test_invalid_number(self):
        invoice = self.valid_invoice()
        invoice["subtotal"] = "abc"

        findings = validate_invoice(invoice)

        self.assertIn("INVALID_NUMBER", self.finding_types(findings))

    def test_nan_value(self):
        invoice = self.valid_invoice()
        invoice["subtotal"] = "NaN"

        findings = validate_invoice(invoice)

        self.assertIn("INVALID_NUMBER", self.finding_types(findings))

    def test_infinity_value(self):
        invoice = self.valid_invoice()
        invoice["tax"] = "Infinity"

        findings = validate_invoice(invoice)

        self.assertIn("INVALID_NUMBER", self.finding_types(findings))

    def test_negative_amount(self):
        invoice = self.valid_invoice()
        invoice["subtotal"] = "-100.00"

        findings = validate_invoice(invoice)

        self.assertIn("NEGATIVE_VALUE", self.finding_types(findings))


if __name__ == "__main__":
    unittest.main()
