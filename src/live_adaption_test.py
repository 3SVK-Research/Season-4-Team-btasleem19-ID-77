from fin_doc_pipeline import process_invoice_texts_with_ai
from financial_report import generate_financial_report

invoice_text = """
Invoice Number: LIVE-TEST-001
Vendor: Demo Traders
Date: 2026-12-13
Subtotal: 1000.00
GST: 180.00
Grand Total: 1100.00
"""

invoices, results, explanation = process_invoice_texts_with_ai(
    [invoice_text]
)

print("FINANCIAL VALIDATION:")
print(results)

print("\nADAPTION AI EXPLANATION:")
print(explanation)

report = generate_financial_report(
    invoices,
    results,
    ai_explanation=explanation
)

print("\nFINAL FINANCIAL REPORT:")
print(report)
