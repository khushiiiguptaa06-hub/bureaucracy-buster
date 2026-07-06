# Bureaucracy Buster

### AI-Powered Scholarship Search & Information Extraction System

A full-stack AI application that extracts scholarship information from PDF documents, stores it in a structured database, and provides an interactive search interface.

> Transforming lengthy scholarship PDFs into a searchable database using Generative AI.

---

## Overview

Finding relevant scholarships is often frustrating because students must manually read lengthy PDF documents to locate eligibility criteria, deadlines, award details, and application links.

**Bureaucracy Buster** automates this process by extracting text from scholarship PDFs, using a Large Language Model (LLM) to convert unstructured information into structured data, storing it in a SQLite database, and providing an interactive Streamlit dashboard for instant searching.

---

## Problem Statement

Students spend hours searching through large scholarship documents just to answer questions like:

- Am I eligible?
- What is the deadline?
- How much is the scholarship worth?
- Where do I apply?

The information exists, but it is scattered across long PDFs and difficult to search efficiently.

---

## Solution

Bureaucracy Buster automates scholarship discovery through the following pipeline:

- Extracts text from scholarship PDFs
- Uses Groq Llama 3 to structure the information
- Stores the extracted data in a SQLite database
- Allows users to instantly search scholarships through a Streamlit web application

---

## Features

- PDF text extraction using **pdfplumber**
- AI-powered information extraction with **Groq Llama 3**
- Structured scholarship storage in **SQLite**
- Dynamic keyword-based scholarship search
- Interactive Streamlit dashboard
- Secure API key management using `.env`

---

## Workflow

1. Extract text from scholarship PDFs
2. Use Groq LLM to generate structured scholarship information
3. Store extracted records in a SQLite database
4. Search scholarships through an interactive Streamlit dashboard

---

## Project Architecture

> *(Architecture diagram will be added after the project is fully completed.)*

```
Scholarship PDFs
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
| Groq API (Llama 3.3) | AI Information Extraction |
| SQLite | Database |
| Pandas | SQL Query Handling |
| Streamlit | Web Dashboard |
| Git & GitHub | Version Control |

---

## Project Status

Current Version: **In Development**

Completed:
- PDF Text Extraction
- AI-based Information Extraction
- SQLite Database Integration
- Interactive Streamlit Dashboard
- Scholarship Search Functionality

Planned:
- OCR Support
- PDF Upload through Dashboard
- Improved UI/UX
- Deployment

---

## Project Structure

```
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

## How It Works

1. Place scholarship PDFs inside the `raw_pdfs` folder.
2. Run `main.py` to:
   - Extract text
   - Process it using Groq AI
   - Store structured data in SQLite
3. Launch the Streamlit application.
4. Search scholarships instantly using keywords.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/khushiiiguptaa06-hub/bureaucracy-buster.git
```

Move into the project directory:

```bash
cd bureaucracy-buster
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it (Windows):

```bash
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Generate the scholarship database:

```bash
python main.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

---

## Example Search

Search using keywords such as:

- Engineering
- Merit
- Foreign
- ICCR
- PM Scholarship

The dashboard instantly filters matching scholarships from the database.

---

## Future Improvements

- Upload PDFs directly through the web interface
- OCR support for scanned documents
- Responsive and user-friendly dashboard UI
- Scholarship analytics and visualizations
- Cloud deployment
- User authentication
- Bookmark favorite scholarships

---

## Demo

Demo GIF and architecture diagram will be added in the final version of the project.

---

## Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

## License

This project is intended for educational and portfolio purposes.

---

## Author

**Khushi Gupta**

GitHub: https://github.com/khushiiiguptaa06-hub