# DocAnalyzer — PDF Data Extractor

Upload a PDF and instantly extract structured data — names, dates, numbers, emails, and key phrases.

Built with **FastAPI** and **Python**. No external APIs or sign-up required.

---

## What it extracts

- 👤 Names & Organizations
- 📅 Dates & Timelines
- 🔢 Numbers, amounts & percentages
- 📧 Email addresses
- 💡 Key phrases & recurring terms
- 📋 Auto-generated summary

---

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI, Python |
| PDF Parsing | pypdf |
| Extraction | Regex + text processing |
| Frontend | HTML, CSS, JS |

---

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/docanalyzer.git
cd docanalyzer
```

### 2. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Run the server

```bash
uvicorn main:app --reload
```

### 4. Open the app

Visit `http://localhost:8000`

---

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/analyze` | Upload PDF and extract data |

---

## Project Structure

```
docanalyzer/
├── backend/
│   ├── main.py          # FastAPI routes
│   ├── extractor.py     # PDF parsing & extraction logic
│   └── requirements.txt
└── frontend/
    └── index.html       # UI
```

> Note: Results may vary depending on PDF formatting. 
> Works best with text-based PDFs.
