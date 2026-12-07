import unittest
from invoice_extractor import extract_invoice_data


class TestInvoiceExtractor(unittest.TestCase):

    def test_extract_all_invoice_fields(self):
        text = """
        Invoice Number: INV-2026-001
        Vendor: ABC Traders
        Date: 2026-12-01
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1180.00
        """

        result = extract_invoice_data(text)

        self.assertEqual(result["invoice_number"], "INV-2026-001")
        self.assertEqual(result["vendor"], "ABC Traders")
        self.assertEqual(result["date"], "2026-12-01")
        self.assertEqual(result["subtotal"], "1000.00")
        self.assertEqual(result["tax"], "180.00")
        self.assertEqual(result["total"], "1180.00")

    def test_extract_amounts_with_commas(self):
        text = """
        Subtotal: 10,000.00
        Tax: 1,800.00
        Grand Total: 11,800.00
        """

        result = extract_invoice_data(text)

        self.assertEqual(result["subtotal"], "10000.00")
        self.assertEqual(result["tax"], "1800.00")
        self.assertEqual(result["total"], "11800.00")

    def test_extract_indian_currency_format(self):
        text = """
        Subtotal: Rs. 500.00
        GST: INR 90.00
        Total: ₹590.00
        """

        result = extract_invoice_data(text)

        self.assertEqual(result["subtotal"], "500.00")
        self.assertEqual(result["tax"], "90.00")
        self.assertEqual(result["total"], "590.00")

    def test_missing_fields_return_none(self):
        result = extract_invoice_data("No invoice information available")

        for field in [
            "invoice_number", "vendor", "date",
            "subtotal", "tax", "total"
        ]:
            self.assertIsNone(result[field])


if __name__ == "__main__":
    unittest.main()
