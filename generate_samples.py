"""Generate 4 sample supplier invoices as PDFs for the extractor demo.

Run: python generate_samples.py
Output: sample_invoices/invoice_001.pdf ... invoice_004.pdf
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_invoices")

INVOICES = [
    {
        "supplier": "Marine Parts Co",
        "address": "12 Quai Antoine Ier, Monaco",
        "invoice_no": "INV-2026-001",
        "date": "2026-11-15",
        "currency": "EUR",
        "items": [
            ("Engine oil filter", 2, 45.00),
            ("Spark plug set", 1, 120.00),
            ("Fuel pump gasket", 4, 8.50),
        ],
    },
    {
        "supplier": "Azur Fuel Services",
        "address": "Port Hercule, Monaco",
        "invoice_no": "INV-2026-002",
        "date": "2026-11-22",
        "currency": "EUR",
        "items": [
            ("Marine diesel, 200L", 1, 320.00),
            ("Delivery surcharge", 1, 25.00),
        ],
    },
    {
        "supplier": "Riviera Provisions",
        "address": "28 Boulevard Albert Ier, Monaco",
        "invoice_no": "INV-2026-003",
        "date": "2026-12-03",
        "currency": "EUR",
        "items": [
            ("Fresh produce box", 3, 60.00),
            ("Mineral water (24x)", 2, 18.00),
            ("Cleaning supplies", 1, 45.50),
        ],
    },
    {
        "supplier": "Monaco Yacht Cleaning",
        "address": "17 Avenue de la Costa, Monaco",
        "invoice_no": "INV-2026-004",
        "date": "2026-12-10",
        "currency": "EUR",
        "items": [
            ("Exterior wash", 1, 250.00),
            ("Interior deep clean", 1, 180.00),
            ("Teak deck treatment", 1, 95.00),
        ],
    },
]


def make_invoice(path, inv):
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4
    y = h - 60
    c.setFont("Helvetica-Bold", 16)
    c.drawString(60, y, "INVOICE")
    y -= 30
    c.setFont("Helvetica", 11)
    c.drawString(60, y, "Supplier: " + inv["supplier"])
    y -= 16
    c.drawString(60, y, "Address: " + inv["address"])
    y -= 16
    c.drawString(60, y, "Invoice No: " + inv["invoice_no"])
    y -= 16
    c.drawString(60, y, "Date: " + inv["date"])
    y -= 16
    c.drawString(60, y, "Currency: " + inv["currency"])
    y -= 24
    c.setFont("Helvetica-Bold", 11)
    c.drawString(60, y, "Items:")
    y -= 18
    c.setFont("Helvetica", 11)
    total = 0.0
    for desc, qty, unit in inv["items"]:
        amt = qty * unit
        total += amt
        c.drawString(60, y, desc + " | " + str(qty) + " | " + format(unit, ".2f") + " | " + format(amt, ".2f"))
        y -= 16
    y -= 8
    c.setFont("Helvetica-Bold", 11)
    c.drawString(60, y, "Total: " + format(total, ".2f") + " " + inv["currency"])
    c.save()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for i, inv in enumerate(INVOICES, 1):
        path = os.path.join(OUT_DIR, "invoice_" + format(i, "03d") + ".pdf")
        make_invoice(path, inv)
        print("wrote " + path)


if __name__ == "__main__":
    main()
