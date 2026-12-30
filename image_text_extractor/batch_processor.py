from extractions.text_pdf_extract import extract_text_from_invoice
from pathlib import Path    

folder = Path("image_text_extractor/data/invoices")
output_folder = Path("image_text_extractor/extracted_md")

pdf_files = list(folder.glob("*.pdf"))

output_folder.mkdir(parents=True, exist_ok=True)
for pdf in pdf_files:

    md=extract_text_from_invoice(pdf)

    with open(output_folder / f"{pdf.stem}.md", "w", encoding="utf-8") as file:
        file.write(md)
    print("Saved:", pdf.name)