import docx2txt
import PyPDF2
import re

def parse_resume(filepath):
    text = ""
    if filepath.endswith(".pdf"):
        with open(filepath, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text()
    elif filepath.endswith(".docx"):
        text = docx2txt.process(filepath)
    else:
        return {"name": "Unknown", "email": "Unknown", "skills": []}

    email_match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    email = email_match.group(0) if email_match else "Not found"

    lines = text.split("\n")
    name = lines[0] if lines else "Unknown"

    skills_keywords = ["Python", "Java", "C++", "SQL", "Flask", "Django", "Machine Learning", "AI", "NLP"]
    skills_found = [skill for skill in skills_keywords if skill.lower() in text.lower()]

    return {"name": name, "email": email, "skills": skills_found}
