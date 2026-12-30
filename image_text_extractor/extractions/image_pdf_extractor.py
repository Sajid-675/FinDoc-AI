import pymupdf

def extract_text_using_ocr(invoice):

    doc = pymupdf.open(invoice)

    extracted_text = ""

    for page in doc:

        textpage = page.get_textpage_ocr(
            tessdata=r"C:\Program Files\Tesseract-OCR\tessdata"
        )

        text = page.get_text(textpage=textpage)

        extracted_text += text + "\n"

    doc.close()

    return extracted_text


