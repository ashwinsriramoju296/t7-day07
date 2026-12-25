# Invoice Extractor: Technical Note

For: a Monaco yacht-management company
From: Ashwin Sriramoju, AI-First Forward Deploy Engineer
Date: 2026-12-25

## What this is

You receive about 40 supplier invoices a month as PDFs. You need one clean
monthly cost table. This tool reads those PDFs and writes one CSV row per
line item: date, supplier, line item, amount, currency.

## How it works (5 steps)

1. You drop the month's PDF invoices into one folder.
2. The tool opens each PDF with pdfplumber and reads its text.
3. It finds the header fields (Supplier, Date, Currency) with simple pattern
   matching.
4. It finds each line item in the "Items:" section and reads its amount.
5. It writes one CSV file with one row per line item, and prints a short log.

## What it does with a bad file

If a PDF is corrupt, empty, or has no text (for example a scanned image),
the tool does not stop. It skips that file, prints a SKIP line with the
reason, and continues with the rest. The CSV still contains every invoice
that could be read. You review the SKIP lines and re-send those invoices.

## Cost to run per month

Assumption: the tool runs on a normal office laptop or a small server you
already own. It uses only free, open-source libraries (pdfplumber, reportlab
for samples). There is no paid API and no cloud account.

- Software cost: 0 EUR per month.
- Hardware cost: 0 EUR extra, using existing machine.
- Time: about one minute for 40 invoices on a laptop.

If you later want automatic email intake or cloud storage, that is extra
and not included here.

## What it will not do

- It will not read scanned or photographed invoices (no OCR).
- It will not guess missing fields. If a field is missing, the file is
  skipped and flagged.
- It will not match invoices to purchase orders or check prices.
- It will not handle invoices in languages other than the layout used here.
- It will not send, store, or share data anywhere. Files stay on your machine.

## Three questions before a real deploy

1. Are your real invoices text-based PDFs, or scanned images? (This decides
   if we need OCR.)
2. What currencies do your suppliers use, and do you want one currency in
   the final table or keep the original?
3. Where should the CSV go each month: a folder, email, or your accounting
   system?
