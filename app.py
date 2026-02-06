from datetime import datetime
import re

import pdfplumber
import spacy
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_

app = Flask(__name__)

# Database configuration (SQLite file in project root)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///resumes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

nlp = spacy.load("en_core_web_sm")


class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(256))
    email = db.Column(db.String(256))
    phone = db.Column(db.String(64))
    skills = db.Column(db.Text)  # comma-separated list of skills
    resume_text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


def extract_email(text):
    email = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return email[0] if email else "Not Found"


def extract_phone(text):
    phone = re.findall(r"\+?\d[\d -]{8,12}\d", text)
    return phone[0] if phone else "Not Found"


def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return "Not Found"


def extract_skills(text):
    skills_list = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Machine Learning",
        "Flask",
        "Django",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "MongoDB",
        "NodeJS",
    ]

    skills_found = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            skills_found.append(skill)

    return skills_found if skills_found else ["Not Found"]


@app.route("/", methods=["GET", "POST"])
def home():
    data = None
    if request.method == "POST":
        file = request.files["resume"]
        text = extract_text_from_pdf(file)

        skills = extract_skills(text)
        data = {
            "name": extract_name(text),
            "email": extract_email(text),
            "phone": extract_phone(text),
            "skills": skills,
            "resume_text": text,
        }

        # Persist parsed data to the database for later searching
        resume = Resume(
            name=data["name"],
            email=data["email"],
            phone=data["phone"],
            skills=", ".join(skills) if isinstance(skills, list) else str(skills),
            resume_text=text,
        )
        db.session.add(resume)
        db.session.commit()

    return render_template("index.html", data=data)


@app.route("/search")
def search_resumes():
    query = request.args.get("q", "").strip()
    resumes_query = Resume.query.order_by(Resume.created_at.desc())

    if query:
        wildcard = f"%{query}%"
        resumes_query = resumes_query.filter(
            or_(
                Resume.name.ilike(wildcard),
                Resume.email.ilike(wildcard),
                Resume.phone.ilike(wildcard),
                Resume.skills.ilike(wildcard),
                Resume.resume_text.ilike(wildcard),
            )
        )

    resumes = resumes_query.limit(50).all()
    return render_template("search.html", resumes=resumes, query=query)

if __name__ == "__main__":
    # Ensure tables exist before starting the dev server
    with app.app_context():
        db.create_all()
    app.run(debug=True)
