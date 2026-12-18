import csv
import re
from pathlib import Path

SKILLS_FILE = Path(__file__).resolve().parent.parent / "data" / "skills.csv"

SYNONYMS = {
    "js": "javascript",
    "sklearn": "scikit-learn",
    "ml": "machine learning",
    "dsa": "data structures",
    "node": "node.js",
}

def load_skills(path=SKILLS_FILE):
    with open(path, encoding="utf-8") as f:
        return [r["skill"].strip().lower() for r in csv.DictReader(f) if r["skill"].strip()]

def extract_skills(text, skills=None):
    skills = skills or load_skills()
    text = text.lower()
    found = set()
    for term in skills + list(SYNONYMS):
        pattern = r"(?<![a-z0-9+#.])" + re.escape(term) + r"(?![a-z0-9+#])"
        if re.search(pattern, text):
            found.add(SYNONYMS.get(term, term))
    return found