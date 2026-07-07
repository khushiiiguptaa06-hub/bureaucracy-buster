# Bureaucracy Buster

### AI-Powered Scholarship Discovery Platform

> Transforming lengthy scholarship PDFs into structured, searchable scholarship data using Generative AI.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![SQLite](https://img.shields.io/badge/SQLite-Database-green)
![Groq](https://img.shields.io/badge/Groq-LLM-purple)
![Status](https://img.shields.io/badge/Status-MVP-success)

---

## Overview

Students often spend hours reading lengthy scholarship PDF documents to find eligibility criteria, deadlines, award amounts, and application links.

**Bureaucracy Buster** automates this workflow by extracting information using **Groq Llama 3**, converting unstructured text into structured JSON, storing it in a **SQLite database**, and enabling instant scholarship search through an interactive **Streamlit dashboard**.

---

## Why Bureaucracy Buster?

Scholarship information is usually scattered across lengthy PDF documents, making it difficult and time-consuming for students to identify opportunities that match their eligibility.

Bureaucracy Buster simplifies this process by combining **document processing**, **Generative AI**, and **database search** into a single workflow.

---

## Problem Statement

Students often need to manually search through multiple scholarship PDFs just to answer questions like:

- Am I eligible?
- What is the application deadline?
- How much is the scholarship worth?
- Where can I apply?

Although this information already exists, it is buried inside lengthy, unstructured documents.

---

## Solution

Bureaucracy Buster provides an end-to-end AI pipeline that:

1. Extracts text from scholarship PDF documents.
2. Uses **Groq Llama 3** to convert unstructured text into structured JSON.
3. Stores the extracted scholarship information inside a **SQLite database**.
4. Enables users to instantly search scholarships using an interactive **Streamlit dashboard**.

---

## Features

- PDF text extraction using **pdfplumber**
- AI-powered scholarship information extraction using **Groq Llama 3**
- Structured scholarship storage with **SQLite**
- Dynamic keyword-based scholarship search
- Interactive Streamlit dashboard
- Secure API key management using `.env`

---

## Workflow

```text
Scholarship PDFs
        │
        ▼
 PDF Text Extraction
        │
        ▼
 Groq Llama 3
        │
        ▼
 Structured JSON
        │
        ▼
 SQLite Database
        │
        ▼
 Streamlit Dashboard
```

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| pdfplumber | PDF Text Extraction |
| Groq API (Llama 3.3 70B Versatile) | AI Information Extraction |
| SQLite | Database |
| Pandas | Database Query Handling |
| Streamlit | Interactive Web Dashboard |
| Git & GitHub | Version Control |

---

## Current Status

**Version:** MVP (Minimum Viable Product)

### Completed

- PDF Text Extraction
- AI-powered Scholarship Information Extraction
- SQLite Database Integration
- Dynamic Scholarship Search
- Interactive Streamlit Dashboard

### Planned

- OCR support for scanned PDFs
- PDF upload through the dashboard
- Improved UI/UX
- Flask-based frontend
- Cloud deployment

---

## Project Structure

```text
Bureaucracy_Buster/
│
├── raw_pdfs/
├── scanned_pdfs/
│
├── extractor.py
├── ai_brain.py
├── database_builder.py
├── db_utils.py
├── main.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/khushiiiguptaa06-hub/bureaucracy-buster.git
```

Navigate to the project directory

```bash
cd bureaucracy-buster
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment (Windows)

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Generate the scholarship database

```bash
python main.py
```

Launch the Streamlit dashboard

```bash
streamlit run app.py
```

---

## Example Search Queries

Search using keywords such as:

- ICCR
- Merit
- Foreign Students
- Engineering
- PM Scholarship

---

## Dashboard Preview

> Dashboard screenshots, architecture diagram, and demo GIF will be added in the next release.

---

## Future Improvements

- OCR support for scanned scholarship documents
- Direct PDF upload from the dashboard
- AI-powered eligibility matching
- Scholarship recommendation engine
- Advanced filtering and sorting
- Responsive dashboard redesign
- Flask frontend
- Cloud deployment

---

## Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork this repository and submit a pull request.

---

## License

This project is intended for educational and portfolio purposes.

---

## Author

**Khushi Gupta**

B.Tech Computer Science & Engineering

Aspiring AI/ML Engineer

GitHub: <https://github.com/khushiiiguptaa06-hub>