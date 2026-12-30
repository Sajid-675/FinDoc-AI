from extractions.inv_extractor import extract_invoice_text
from pathlib import Path    

folder = Path("image_text_extractor/data/invoices")
output_folder = Path("image_text_extractor/extracted_md")

pdf_files = list(folder.glob("*.pdf"))

output_folder.mkdir(parents=True, exist_ok=True)
for pdf in pdf_files:

    md=extract_invoice_text(pdf)

    with open(output_folder / f"{pdf.stem}.md", "w", encoding="utf-8") as file:
        file.write(md)
    print("Saved:", pdf.name)