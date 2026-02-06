# Automated Resume Parser

Modern Flask web app that lets you **upload PDF resumes**, automatically **extract key candidate details**, and **store everything in a searchable SQLite database**.

---

## Features

- **PDF upload UI** with a clean, responsive design.
- **Text extraction** from PDFs using `pdfplumber`.
- **NLP-based name detection** using `spaCy` (`en_core_web_sm` model).
- **Regex-based email and phone extraction**.
- **Skill detection** from a predefined skill list.
- **SQLite storage** of every parsed resume via SQLAlchemy.
- **Search page** to query stored resumes by name, email, phone, skills, or any keyword in the resume text.

---

## Requirements

- **Python** 3.9+ (3.10/3.11 also work fine)
- **pip** (Python package manager)

Python dependencies are listed in `requirements.txt`:

- `flask`
- `flask_sqlalchemy`
- `pdfplumber`
- `spacy`

You also need the English spaCy model:

```bash
python -m spacy download en_core_web_sm
```

---

## Setup

1. **Clone or download** this project, then in a terminal:

   ```bash
   cd "PROJECT 2 Automated Resume Parser"
   ```

2. (Optional but recommended) **Create and activate a virtual environment**:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # on Windows
   # source .venv/bin/activate  # on macOS / Linux
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

---

## Running the app

From the project folder:

```bash
python app.py
```

By default Flask will start on `http://127.0.0.1:5000/`.

Open that URL in your browser to use the app.

---

## Using the app

### 1. Upload & parse a resume

1. Go to `http://127.0.0.1:5000/`.
2. Click **“Choose a PDF file”**, select a resume (`.pdf`).
3. Click **“Upload & Parse”**.
4. The page will show:
   - Extracted **name**, **email**, **phone**, **skills**.
   - The full **resume text** (scrollable).

Each upload is also **stored in the database**.

### 2. Search stored resumes

- On the home page, click **“Search stored resumes →”**.
- Or directly open `http://127.0.0.1:5000/search`.
- Type any of the following into the search box:
  - Candidate name
  - Email / phone
  - A skill (e.g. `Python`, `React`)
  - Any keyword that appears in the resume text

The results page lists matching resumes with basic details and a short text preview.

---

## Data storage

- The app uses **SQLite** via SQLAlchemy with a `Resume` model that includes:
  - `name`, `email`, `phone`
  - `skills` (comma-separated string)
  - `resume_text`
  - `created_at` timestamp
- The database file is `resumes.db` (managed automatically by the app).

No manual migrations are required; the tables are created when the app starts.

---

## Project structure

```text
PROJECT 2 Automated Resume Parser/
├─ app.py               # Main Flask application
├─ requirements.txt     # Python dependencies
├─ README.md            # This documentation
├─ static/
│  └─ css/
│     └─ style.css      # Global styles for the UI
└─ templates/
   ├─ index.html        # Upload & parse page
   └─ search.html       # Search stored resumes
```

---

## Notes

- This project is intended as a **simple demo / learning tool**, not a production-ready applicant tracking system.
- You can extend it by:
  - Adding more advanced NLP models.
  - Expanding the skills list or making it configurable.
  - Adding authentication and role-based access for real team use.
