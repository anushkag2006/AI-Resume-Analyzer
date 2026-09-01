import re
import spacy

# Load spaCy model (make sure it's downloaded: python -m spacy download en_core_web_sm)
nlp = spacy.load("en_core_web_sm")

SKILLS = {
    "python", "java", "sql", "aws", "docker", "kubernetes",
    "machine learning", "deep learning", "nlp", "react", "django",
    "project management", "agile", "scrum",
    "tensorflow", "pytorch", "pandas", "numpy", "scikit-learn",
    "c++", "c#", "javascript", "typescript", "html", "css",
    "flask", "spring", "spring boot", "mysql", "postgresql",
    "mongodb", "azure", "gcp", "jenkins", "git", "linux",
    # Feel free to add many more skills as strings
}

def extract_skills(text):
    found = set()
    text_lower = text.lower()

    # 1. Dictionary exact match (case-insensitive)
    for skill in SKILLS:
        if skill in text_lower:
            found.add(skill)

    # 2. Regex for versioned skills (e.g., Python 3.8)
    pattern = r'\b(Python|Java|C\+\+|C#|R|JavaScript)\s*[\d.]+'
    for match in re.finditer(pattern, text, re.IGNORECASE):
        found.add(match.group(0))

    # 3. spaCy entity recognition (optional – only works if you have a custom NER model)
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "SKILL":   # This will rarely fire without custom training
            found.add(ent.text)

    return list(found)