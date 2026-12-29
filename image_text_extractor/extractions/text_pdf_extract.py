import pymupdf

def extract_text_from_invoice(invoice):
    doc = pymupdf.open(invoice)

    md = doc.to_markdown()

    with open("extracted/invoice_text.txt", "w", encoding="utf-8") as f:
        f.write(md)

extract_text_from_invoice("extractions\\xyz_traders.pdf")