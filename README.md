# t7-day07: Invoice Extractor

Extract supplier invoice lines from PDFs into one CSV.

Scenario: a Monaco yacht-management company receives about 40 supplier
invoices a month as PDFs and needs a clean monthly cost table.

## Setup

```
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Generate sample invoices

```
.venv/bin/python generate_samples.py
```

## Run the extractor

```
.venv/bin/python extractor.py sample_invoices output/invoices.csv
```

## Run tests

```
.venv/bin/python -m pytest -q
```

## Files

- extractor.py: main tool
- generate_samples.py: makes 4 sample invoice PDFs
- sample_invoices/: the 4 sample PDFs
- tests/test_extractor.py: pytest tests
- docs/technical_note.md: client-facing note
