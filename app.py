from flask import Flask, render_template, request
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Fixed Job Description Keywords
KEYWORDS = [
    "python", "py",
    "core python",
    "advanced python",
    "python programming",
    "python developer",
    "python engineer",
    "python scripting",
    "object oriented programming", "oop", "oops",
    "data structures", "dsa",
    "django orm",
    "flask",
    "django",
    "fastapi",
    "bottle",
    "pyramid",
    "pytest",
    "git",
    "github",
    "gitlab",
    "version control",
    "venv",
    "pip",
    "pipenv",
    "conda",
    "anaconda",
    "scrapy",
    "selenium",
    "robot framework",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "data analysis",
    "machine learning", "ml",
    "scikit-learn", "sklearn",
    "tensorflow",
    "pytorch",
    "keras",
    "pycharm",
    "jupyter notebook",
    "spyder",
]

# Extract text from PDF
def extract_text_from_pdf(path):
    text = ""
    try:
        with open(path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text()
    except:
        pass
    return text.lower()

# Extract text from TXT
def extract_text_from_txt(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read().lower()
    except:
        return ""

# Calculate score
def calculate_score(text):
    score = 0
    for keyword in KEYWORDS:
        if keyword in text:
            score += 1
    return score

@app.route("/", methods=["GET", "POST"])
def index():
    results = []

    if request.method == "POST":
        scores = {}

        resumes = request.files.getlist("resumes")

        for resume in resumes:
            filename = resume.filename
            path = os.path.join(UPLOAD_FOLDER, filename)
            resume.save(path)

            text = ""

            if filename.endswith(".pdf"):
                text = extract_text_from_pdf(path)
            elif filename.endswith(".txt"):
                text = extract_text_from_txt(path)
            else:
                text = ""   # Image resumes ignored (real ATS limitation)

            score = calculate_score(text)
            scores[filename] = score

        results = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)