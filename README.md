# Bureaucracy Buster 

### AI-powered Scholarship Information Extraction Pipeline

Bureaucracy Buster is a Python-based AI application that automatically extracts important information from scholarship PDF documents and converts unstructured text into structured JSON.

Instead of manually reading lengthy scholarship brochures, the application processes PDF files, extracts the text, sends it to a Large Language Model (Groq Llama 3.3), and returns clean, structured scholarship information.

---

##  Features

-  Extract text from scholarship PDF documents
-  AI-powered information extraction using Groq (Llama 3.3)
-  Convert unstructured text into structured JSON
-  Process multiple scholarship PDFs automatically
-  Secure API key management using `.env`
-  Modular project structure following software engineering principles

---

## Project Structure

```text
Bureaucracy_Buster/
│
├── ai_brain.py          # AI extraction module
├── extractor.py         # PDF text extraction
├── main.py              # Main pipeline
├── raw_pdfs/            # Input PDF files
├── scanned_pdfs/        # Scanned PDFs (future OCR support)
├── requirements.txt
├── README.md
├── .gitignore
└── .env                 # Not included in GitHub
```

---

##  Technologies Used

- Python
- pdfplumber
- Groq API
- Llama 3.3 70B
- JSON
- python-dotenv

---

##  Workflow

```text
PDF Documents
      │
      ▼
PDF Text Extraction
      │
      ▼
Groq LLM
      │
      ▼
Structured JSON
      │
      ▼
Final Scholarship Dataset
```

---

##  JSON Output Format

```json
{
    "scholarship_name": "ICCR Scholarships Academic Year 2026-27",
    "eligibility_criteria": "Foreign Students",
    "deadline": null,
    "award_amount": null,
    "application_link": "https://a2ascholarships.iccr.gov.in"
}
```

---

##  Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd Bureaucracy_Buster
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_api_key_here
```

Run the project

```bash
python main.py
```

---

##  Future Improvements

- OCR support for scanned PDFs
- Export results to CSV and Excel
- Streamlit web application
- Better prompt engineering
- Deadline normalization
- Award amount standardization
- Scholarship search interface

---

##  Author

**Khushi Gupta**

B.Tech Computer Science Engineering

Aspiring AI/ML Engineer 