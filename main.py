from extractor import extract_text_from_pdf
from ai_brain import extract_scholarship_data
from database_builder import save_to_database
import os
import json

pdf_folder = "raw_pdfs"
all_scholarships = []

for file in os.listdir(pdf_folder):

    if file.endswith(".pdf"):

        pdf_path = os.path.join(pdf_folder, file)

        text = extract_text_from_pdf(pdf_path)

        scholarship = extract_scholarship_data(text)

        all_scholarships.append(scholarship)

print(json.dumps(all_scholarships, indent=4))

save_to_database(all_scholarships)