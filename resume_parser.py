import pdfplumber
import re
import hashlib

def hash_text(text):
    return hashlib.md5(text.encode('utf-8')).hexdigest()

def parseResume(filepath):
    with pdfplumber.open(filepath) as pdf:
        text = " ".join([page.extract_text() for page in pdf.pages if page.extract_text()])

    resume_hash = hash_text(text)

    nameMatch = re.search(r'([A-Z][a-z]+\s[A-Z][a-z]+)', text)
    candidateName = nameMatch.group(0) if nameMatch else "Unknown"

    emailMatch = re.search(r'[\w\.-]+@[\w\.-]+', text)
    email = emailMatch.group(0) if emailMatch else "Unknown"

    phoneMatch = re.search(r'(\d{3}[-.\s]??\d{3}[-.\s]??\d{4}|\(\d{3}\)\s*\d{3}[-.\s]??\d{4}|\d{3}[-.\s]??\d{4})', text)
    phone = phoneMatch.group(0) if phoneMatch else "Unknown"

    skills = ["python", "machine", "learning", "data", "scientist", "developer", "tensorflow", "pytorch", "git", "docker", "skills", "nlp"]
    skillsFound = [skill.lower() for skill in skills if skill.lower() in text.lower()]

    return {
        "name": candidateName,
        "email": email,
        "phone": phone,
        "skills": skillsFound,
        "hash": resume_hash
    }