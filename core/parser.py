from pathlib import Path
import pdfplumber
from docx import Document

def extract_text(path: str) -> str:
    suffix = Path(path).suffix.lower()
    if suffix == ".pdf":
        with pdfplumber.open(path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    elif suffix == ".docx":
        text = "\n".join(p.text for p in Document(path).paragraphs)
    else:
        raise ValueError("Unsupported file type. Use PDF or DOCX.")

    text = text.strip()
    if not text:
        raise ValueError("No text found. The file may be a scanned image.")
    return text