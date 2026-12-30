from extractions.text_pdf_extract import extract_text_from_invoice
from pathlib import Path    

folder = Path("data/invoices")
pdf_files = list(folder.glob("*.pdf"))

for pdf in pdf_files:

    md=extract_text_from_invoice(pdf)

    with open(f"extracted_md/{pdf.stem}.md", "w", encoding="utf-8") as file:
        file.write(md)

    print("Saved:", pdf.name)