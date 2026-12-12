
"""
FinDoc AI - Adaption Explanation Tests

Uses mocked Adaption responses.
No real API calls or credits are used.
"""

import os
import sys
import unittest
from unittest.mock import patch, MagicMock

from adaption_explainer import explain_validation_results


class TestAdaptionExplainer(unittest.TestCase):

    def setUp(self):
        self.invoices = [
            {
                "invoice_number": "INV-001",
                "vendor": "ABC Traders",
                "subtotal": "1000.00",
                "tax": "180.00",
                "total": "1180.00"
            }
        ]

        self.results = [
            {
                "status": "VALID",
                "findings": []
            }
        ]

    def test_invalid_invoice_input(self):
        with self.assertRaises(TypeError):
            explain_validation_results("invalid", self.results)

    def test_invalid_results_input(self):
        with self.assertRaises(TypeError):
            explain_validation_results(self.invoices, "invalid")

    def test_mismatched_list_lengths(self):
        with self.assertRaises(ValueError):
            explain_validation_results(
                self.invoices,
                self.results + self.results
            )

    def test_invalid_invoice_record(self):
        with patch.dict(os.environ, {"ADAPTION_API_KEY": "test-key"}):
            with self.assertRaises(TypeError):
                explain_validation_results(
                    ["invalid"],
                    self.results
                )

    def test_invalid_result_record(self):
        with patch.dict(os.environ, {"ADAPTION_API_KEY": "test-key"}):
            with self.assertRaises(TypeError):
                explain_validation_results(
                    self.invoices,
                    ["invalid"]
                )

    def test_missing_api_key(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                explain_validation_results(
                    self.invoices,
                    [{
                        "status": "REVIEW_REQUIRED",
                        "findings": [
                            {"type": "TOTAL_MISMATCH"}
                        ]
                    }]
                )

    def test_valid_invoice_skips_api_call(self):
        with patch.dict(os.environ, {"ADAPTION_API_KEY": "test-key"}):
            result = explain_validation_results(
                self.invoices,
                self.results
            )

        self.assertIn("detected no issues", result)

    @patch.dict(os.environ, {"ADAPTION_API_KEY": "test-key"})
    def test_adaption_explanation(self):
        mock_client_class = MagicMock()
        mock_client = mock_client_class.return_value
        mock_client.responses.create.return_value.output_text = (
            "The invoice total requires review."
        )

        mock_module = MagicMock()
        mock_module.Adaption = mock_client_class

        with patch.dict(sys.modules, {"adaption": mock_module}):
            result = explain_validation_results(
                self.invoices,
                [{
                    "status": "REVIEW_REQUIRED",
                    "findings": [
                        {
                            "type": "TOTAL_MISMATCH",
                            "message": "Expected 1180.00 but found 1100.00."
                        }
                    ]
                }]
            )

        self.assertEqual(
            result,
            "The invoice total requires review."
        )
        mock_client.responses.create.assert_called_once()

    @patch.dict(os.environ, {"ADAPTION_API_KEY": "test-key"})
    def test_empty_adaption_response(self):
        mock_client_class = MagicMock()
        mock_client_class.return_value.responses.create.return_value.output_text = ""

        mock_module = MagicMock()
        mock_module.Adaption = mock_client_class

        with patch.dict(sys.modules, {"adaption": mock_module}):
            with self.assertRaises(RuntimeError):
                explain_validation_results(
                    self.invoices,
                    [{
                        "status": "REVIEW_REQUIRED",
                        "findings": [
                            {"type": "TOTAL_MISMATCH"}
                        ]
                    }]
                )


if __name__ == "__main__":
    unittest.main()
      
