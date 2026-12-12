
import unittest
from unittest.mock import patch

from fin_doc_pipeline import (
    process_invoice_text,
    process_invoice_texts,
    process_invoice_texts_with_ai
)
from financial_report import generate_financial_report


class TestFinDocPipeline(unittest.TestCase):

    def test_valid_invoice(self):
        text = """
        Invoice Number: INV-001
        Vendor: ABC Traders
        Date: 2026-12-01
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1180.00
        """

        invoice, results = process_invoice_text(text)

        self.assertEqual(invoice["invoice_number"], "INV-001")
        self.assertEqual(invoice["vendor"], "ABC Traders")
        self.assertEqual(results[0]["status"], "VALID")
        self.assertEqual(results[0]["findings"], [])

    def test_total_mismatch(self):
        text = """
        Invoice Number: INV-002
        Vendor: XYZ Stores
        Date: 2026-12-02
        Subtotal: 2000.00
        GST: 360.00
        Grand Total: 2300.00
        """

        invoice, results = process_invoice_text(text)

        self.assertEqual(invoice["invoice_number"], "INV-002")
        self.assertEqual(results[0]["status"], "REVIEW_REQUIRED")
        self.assertIn(
            "TOTAL_MISMATCH",
            [finding["type"] for finding in results[0]["findings"]]
        )

    def test_duplicate_invoice_detection(self):
        text = """
        Invoice Number: INV-001
        Vendor: ABC Traders
        Date: 2026-12-01
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1180.00
        """

        invoices, results = process_invoice_texts([text, text])

        self.assertEqual(len(invoices), 2)
        self.assertEqual(len(results), 2)

        for result in results:
            self.assertEqual(result["status"], "REVIEW_REQUIRED")
            self.assertIn(
                "POSSIBLE_DUPLICATE",
                [finding["type"] for finding in result["findings"]]
            )

    def test_multiple_invoice_processing(self):
        texts = [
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
            """
        ]

        invoices, results = process_invoice_texts(texts)

        self.assertEqual(len(invoices), 2)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["status"], "VALID")
        self.assertEqual(results[1]["status"], "REVIEW_REQUIRED")

    def test_pipeline_to_financial_report(self):
        texts = [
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
            """
        ]

        invoices, results = process_invoice_texts(texts)
        report = generate_financial_report(invoices, results)

        self.assertIn("Invoice: INV-001", report)
        self.assertIn("Status: VALID", report)
        self.assertIn("Invoice: INV-002", report)
        self.assertIn("Status: REVIEW_REQUIRED", report)
        self.assertIn("TOTAL_MISMATCH", report)
        self.assertIn("2000.00 + 360.00", report)
        self.assertIn("Document total: 2300.00", report)
        self.assertIn("Review the invoice calculation.", report)

    def test_duplicate_detection_in_financial_report(self):
        text = """
        Invoice Number: INV-003
        Vendor: Sample Traders
        Date: 2026-12-03
        Subtotal: 500.00
        GST: 90.00
        Grand Total: 590.00
        """

        invoices, results = process_invoice_texts([text, text])
        report = generate_financial_report(invoices, results)

        self.assertEqual(report.count("POSSIBLE_DUPLICATE"), 2)
        self.assertIn("invoice number appears more than once", report)
        self.assertIn("Check the original records", report)

    def test_invoice_texts_must_be_a_list(self):
        with self.assertRaisesRegex(
            TypeError, "must be provided as a list"
        ):
            process_invoice_texts("not a list")

    def test_each_invoice_must_be_text(self):
        with self.assertRaisesRegex(
            TypeError, "Invoice at index 1 must be text"
        ):
            process_invoice_texts(["valid text", 123])

    def test_single_invoice_input_must_be_text(self):
        with self.assertRaisesRegex(
            TypeError, "Invoice input must be text"
        ):
            process_invoice_text(123)

    @patch("adaption_explainer.explain_validation_results")
    def test_ai_pipeline_returns_explanation(self, mock_explain):
        mock_explain.return_value = (
            "The invoice total does not match the calculated amount."
        )

        text = """
        Invoice Number: INV-004
        Vendor: Demo Traders
        Date: 2026-12-04
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1100.00
        """

        invoices, results, explanation = (
            process_invoice_texts_with_ai([text])
        )

        self.assertEqual(len(invoices), 1)
        self.assertEqual(results[0]["status"], "REVIEW_REQUIRED")
        self.assertIn("does not match", explanation)
        mock_explain.assert_called_once_with(invoices, results)

    @patch("adaption_explainer.explain_validation_results")
    def test_ai_pipeline_with_multiple_invoices(self, mock_explain):
        mock_explain.return_value = "Please review the flagged invoices."

        texts = [
            """
            Invoice Number: INV-005
            Vendor: ABC Traders
            Date: 2026-12-05
            Subtotal: 1000.00
            GST: 180.00
            Grand Total: 1180.00
            """,
            """
            Invoice Number: INV-006
            Vendor: XYZ Stores
            Date: 2026-12-06
            Subtotal: 2000.00
            GST: 360.00
            Grand Total: 2300.00
            """
        ]

        invoices, results, explanation = (
            process_invoice_texts_with_ai(texts)
        )

        self.assertEqual(len(invoices), 2)
        self.assertEqual(len(results), 2)
        self.assertEqual(
            explanation,
            "Please review the flagged invoices."
        )
        mock_explain.assert_called_once_with(invoices, results)

    @patch("adaption_explainer.explain_validation_results")
    def test_ai_pipeline_report_integration(self, mock_explain):
        mock_explain.return_value = (
            "The invoice total requires manual review."
        )

        text = """
        Invoice Number: INV-007
        Vendor: Test Traders
        Date: 2026-12-07
        Subtotal: 1000.00
        GST: 180.00
        Grand Total: 1100.00
        """

        invoices, results, explanation = (
            process_invoice_texts_with_ai([text])
        )

        report = generate_financial_report(
            invoices,
            results,
            ai_explanation=explanation
        )

        self.assertIn("ADAPTION AI EXPLANATION", report)
        self.assertIn(
            "The invoice total requires manual review.",
            report
        )
        self.assertIn("TOTAL_MISMATCH", report)


if __name__ == "__main__":
    unittest.main()
