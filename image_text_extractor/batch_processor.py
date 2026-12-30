from extractions.inv_extractor import extract_invoice_text
from pathlib import Path    

BASE_DIR = Path(__file__).parent

folder = BASE_DIR / "data" / "invoices"
output_folder = BASE_DIR / "extracted_md"

pdf_files = list(folder.glob("*.pdf"))

output_folder.mkdir(parents=True, exist_ok=True)
for pdf in pdf_files:

    md=extract_invoice_text(pdf)

    with open(output_folder / f"{pdf.stem}.md", "w", encoding="utf-8") as file:
        file.write(md)
    print("Saved:", pdf.name)