import pymupdf as fitz
import os

pdf_path = "data/CS (AIDS).pdf"

if not os.path.exists(pdf_path):
    print("PDF file not found!")
    exit()

doc = fitz.open(pdf_path)

print("Total pages:", len(doc))

all_text = []

for page_number, page in enumerate(doc, start=1):
    text = page.get_text()

    all_text.append({
        "page": page_number,
        "text": text
    })

print("\nPDF extraction completed!")

for item in all_text[:3]:
    print(f"\n--- Page {item['page']} ---")
    print(item["text"][:500])

os.makedirs("data", exist_ok=True)

with open("data/extracted_text.txt", "w", encoding="utf-8") as file:
    for item in all_text:
        file.write(f"\n--- PAGE {item['page']} ---\n")
        file.write(item["text"])

print("\nExtracted text saved to data/extracted_text.txt")
