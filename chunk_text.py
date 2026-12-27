

import re

input_file = "data/extracted_text.txt"

with open(input_file, "r", encoding="utf-8") as file:
    text = file.read()

pages = re.split(r"--- PAGE (\d+) ---", text)

chunks = []

chunk_size = 500
overlap = 100
min_length = 250

for i in range(1, len(pages), 2):

    page_number = int(pages[i])
    page_text = pages[i + 1].strip()

    # Remove repeated document header
    page_text = re.sub(
        r"AICTE Model Curriculum for UG Degree Course in Computer Science and Engineering \(Artificial Intelligence and Data Science \(AI&DS\)\)",
        "",
        page_text
    )

    # Remove empty lines and extra spaces
    page_text = re.sub(r"\s+", " ", page_text).strip()

    words = page_text.split()
    start = 0

    while start < len(words):

        end = start + chunk_size
        content = " ".join(words[start:end])

        # Ignore chunks containing very little information
        if len(content) >= min_length:

            chunks.append({
                "page": page_number,
                "text": content
            })

        start += chunk_size - overlap

print("Total meaningful chunks:", len(chunks))

with open("data/chunks.txt", "w", encoding="utf-8") as file:

    for i, chunk in enumerate(chunks, start=1):
        file.write(
            f"\n--- CHUNK {i} | PAGE {chunk['page']} ---\n"
        )
        file.write(chunk["text"])

print("Clean chunks saved successfully!")
