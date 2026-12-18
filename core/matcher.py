from core.skills import extract_skills

_model = None

def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def semantic_similarity(resume_text, jd_text):
    from sentence_transformers import util
    a, b = _get_model().encode([resume_text, jd_text])
    return max(0.0, min(1.0, float(util.cos_sim(a, b))))

def skill_overlap(resume_text, jd_text):
    resume_skills = extract_skills(resume_text)
    required = extract_skills(jd_text)
    matched = resume_skills & required
    missing = required - resume_skills
    score = len(matched) / len(required) if required else 0.0
    return score, sorted(matched), sorted(missing)

def match(resume_text, jd_text, w_skill=0.6, w_sem=0.4):
    skill_score, matched, missing = skill_overlap(resume_text, jd_text)
    sem_score = semantic_similarity(resume_text, jd_text)
    final = w_skill * skill_score + w_sem * sem_score
    return {
        "score": round(final * 100, 1),
        "skill_score": round(skill_score * 100, 1),
        "semantic_score": round(sem_score * 100, 1),
        "matched_skills": matched,
        "missing_skills": missing,
    }