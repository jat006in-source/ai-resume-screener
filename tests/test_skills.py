from core.skills import extract_skills

def test_finds_skills_and_synonyms():
    text = "Built APIs in Python and FastAPI. Used sklearn, JS and Machine Learning. Wrote C++."
    result = extract_skills(text)
    assert {"python", "fastapi", "scikit-learn", "javascript", "machine learning", "c++"} <= result
    assert "c" not in result