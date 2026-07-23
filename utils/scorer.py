import re

def calculate_score(text):

    text = text.lower()
    score = 0

    # Contact Information
    if re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text):
        score += 10

    if re.search(r"\b\d{10}\b", text):
        score += 10

    # Professional Links
    if "linkedin" in text:
        score += 10

    if "github" in text:
        score += 10

    # Resume Sections
    sections = [
        "education",
        "skills",
        "projects",
        "experience",
        "certification",
        "internship",
        "achievements"
    ]

    for section in sections:
        if section in text:
            score += 8

    # Limit score to 100
    return min(score, 100)