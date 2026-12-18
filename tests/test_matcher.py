from core.matcher import skill_overlap, match

RESUME = "Python developer with FastAPI, SQL and Docker experience. Built ML models with scikit-learn."
JD = "We need a backend engineer skilled in Python, FastAPI, PostgreSQL and Docker."

def test_skill_overlap_finds_matched_and_missing():
    score, matched, missing = skill_overlap(RESUME, JD)
    assert matched == ["docker", "fastapi", "python"]
    assert missing == ["postgresql"]
    assert score == 0.75

def test_match_returns_all_fields():
    result = match(RESUME, JD)
    assert 0 <= result["score"] <= 100
    assert "postgresql" in result["missing_skills"]