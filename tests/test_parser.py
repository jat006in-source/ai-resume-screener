import pytest
from core.parser import extract_text

def test_rejects_unsupported_file(tmp_path):
    f = tmp_path / "resume.txt"
    f.write_text("hello")
    with pytest.raises(ValueError):
        extract_text(str(f))