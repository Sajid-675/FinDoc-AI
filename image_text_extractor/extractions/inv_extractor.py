from .text_pdf_extract import extract_text_from_invoice
from .image_pdf_extractor import extract_text_using_ocr

def extract_invoice_text(invoice):

    text = extract_text_from_invoice(invoice)

    if text.strip():
        print("Using PyMuPDF")
        return text

    else:
        print("Using OCR")
        return extract_text_using_ocr(invoice)
