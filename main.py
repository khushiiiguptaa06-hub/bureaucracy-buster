import json
import os

from extractor import extract_text_from_pdf
from ai_brain import extract_scholarship_data
from database_builder import save_to_database


pdf_folder = "raw_pdfs"
all_scholarships = []


print("\nReading scholarship PDFs...\n")


for file in os.listdir(pdf_folder):

    if file.endswith(".pdf"):

        pdf_path = os.path.join(pdf_folder, file)

        print(f"Processing: {file}")

        text = extract_text_from_pdf(pdf_path)

        scholarship = extract_scholarship_data(text)

        all_scholarships.append(scholarship)


print("\nExtraction Complete!\n")

print(json.dumps(all_scholarships, indent=4))

print("\nSaving data to SQLite database...\n")

save_to_database(all_scholarships)

print("\nDone! Database updated successfully.\n")