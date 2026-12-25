"""Tests for the invoice extractor."""
import os
import shutil
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_DIR = os.path.join(ROOT, "sample_invoices")

from extractor import extract_one, extract_dir, write_csv


def test_extract_one_returns_rows():
    path = os.path.join(SAMPLE_DIR, "invoice_001.pdf")
    rows, err = extract_one(path)
    assert err is None
    assert len(rows) == 3


def test_extract_one_date():
    path = os.path.join(SAMPLE_DIR, "invoice_001.pdf")
    rows, err = extract_one(path)
    assert rows[0]["date"] == "2026-11-15"


def test_extract_one_supplier():
    path = os.path.join(SAMPLE_DIR, "invoice_001.pdf")
    rows, err = extract_one(path)
    assert rows[0]["supplier"] == "Marine Parts Co"


def test_extract_one_currency():
    path = os.path.join(SAMPLE_DIR, "invoice_001.pdf")
    rows, err = extract_one(path)
    assert rows[0]["currency"] == "EUR"


def test_extract_one_amount_and_item():
    path = os.path.join(SAMPLE_DIR, "invoice_001.pdf")
    rows, err = extract_one(path)
    assert rows[0]["amount"] == "90.00"
    assert rows[0]["line_item"] == "Engine oil filter"


def test_extract_dir_all_four():
    rows, errors = extract_dir(SAMPLE_DIR)
    assert errors == []
    # 3 + 2 + 3 + 3 = 11
    assert len(rows) == 11


def test_malformed_pdf_does_not_crash():
    with tempfile.TemporaryDirectory() as d:
        shutil.copy(os.path.join(SAMPLE_DIR, "invoice_001.pdf"), os.path.join(d, "good.pdf"))
        with open(os.path.join(d, "bad.pdf"), "wb") as f:
            f.write(b"this is not a pdf at all %PDF-1.4 garbage")
        rows, errors = extract_dir(d)
        assert len(errors) >= 1
        assert any("bad.pdf" in e[0] for e in errors)
        # good file still processed
        assert len(rows) == 3


def test_write_csv_header(tmp_path):
    rows = [{"date": "2026-11-15", "supplier": "X", "line_item": "Y", "amount": "10.00", "currency": "EUR"}]
    out = tmp_path / "out.csv"
    write_csv(rows, str(out))
    content = out.read_text()
    assert content.startswith("date,supplier,line_item,amount,currency\n")
    assert "X" in content
