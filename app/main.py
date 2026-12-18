import shutil
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from core.matcher import match
from core.parser import extract_text

app = FastAPI(title="AI Resume Screener")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/match")
async def match_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    suffix = Path(resume.filename or "").suffix.lower()
    if suffix not in {".pdf", ".docx"}:
        raise HTTPException(status_code=400, detail="Upload a PDF or DOCX file.")
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description is empty.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(resume.file, tmp)
        tmp_path = tmp.name

    try:
        text = extract_text(tmp_path)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception:
        raise HTTPException(status_code=422, detail="Could not read the file.")
    finally:
        Path(tmp_path).unlink(missing_ok=True)

    return match(text, job_description)