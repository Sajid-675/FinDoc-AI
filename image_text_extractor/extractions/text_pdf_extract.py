import pymupdf

def extract_text_from_invoice(invoice):
    doc = pymupdf.open(invoice)

    md = doc.to_markdown()
    doc.close()
    return md