"""Extract supplier invoice lines from PDFs into a CSV.

Usage:
    python extractor.py <input_dir> <output_csv>

Reads every *.pdf in input_dir, extracts one row per line item, and
writes a CSV with columns: date, supplier, line_item, amount, currency.
Files that cannot be read are skipped (not crash the run).
"""
import argparse
import csv
import os
import re
import sys

import pdfplumber

ITEM_RE = re.compile(r"^(.+?)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*$")


def _field(text, name):
    m = re.search(r"^" + re.escape(name) + r":\s*(.+)$", text, re.MULTILINE)
    return m.group(1).strip() if m else None


def extract_one(path):
    """Return (rows, error). rows is a list of dicts; error is None or a string."""
    rows = []
    try:
        with pdfplumber.open(path) as pdf:
            text = ""
            for page in pdf.pages:
                t = page.extract_text() or ""
                text += t + "\n"
    except Exception as e:
        return rows, "could not open PDF: " + str(e)
    if not text.strip():
        return rows, "no text found (empty or scanned PDF)"
    supplier = _field(text, "Supplier")
    date = _field(text, "Date")
    currency = _field(text, "Currency")
    if not supplier or not date or not currency:
        return rows, "missing required field (supplier/date/currency)"
    for line in text.splitlines():
        m = ITEM_RE.match(line.strip())
        if m:
            desc, qty, unit, amt = m.groups()
            rows.append({
                "date": date,
                "supplier": supplier,
                "line_item": desc.strip(),
                "amount": amt.strip(),
                "currency": currency,
            })
    if not rows:
        return rows, "no line items found"
    return rows, None


def extract_dir(input_dir):
    """Return (all_rows, errors). errors is list of (filename, reason)."""
    all_rows = []
    errors = []
    for name in sorted(os.listdir(input_dir)):
        if not name.lower().endswith(".pdf"):
            continue
        path = os.path.join(input_dir, name)
        rows, err = extract_one(path)
        if err:
            errors.append((name, err))
            print("SKIP " + name + ": " + err, file=sys.stderr)
        else:
            all_rows.extend(rows)
            print("OK   " + name + ": " + str(len(rows)) + " items", file=sys.stderr)
    return all_rows, errors


def write_csv(rows, out_path):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "supplier", "line_item", "amount", "currency"])
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    ap = argparse.ArgumentParser(description="Extract invoice lines from PDFs into a CSV.")
    ap.add_argument("input_dir", help="directory containing invoice PDFs")
    ap.add_argument("output_csv", help="path to write the output CSV")
    args = ap.parse_args()
    rows, errors = extract_dir(args.input_dir)
    write_csv(rows, args.output_csv)
    print("Wrote " + str(len(rows)) + " rows to " + args.output_csv, file=sys.stderr)
    if errors:
        print("Skipped " + str(len(errors)) + " file(s).", file=sys.stderr)


if __name__ == "__main__":
    main()
