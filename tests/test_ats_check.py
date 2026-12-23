import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from ats_check import check, job_keywords, main  # noqa: E402

JOB = (ROOT / "examples" / "job.txt").read_text()
RESUME = (ROOT / "examples" / "resume.md").read_text()


def test_domain_terms_are_keywords():
    keys = job_keywords(JOB)
    for term in ("kyc", "edd", "cdd", "sql", "sanctions"):
        assert term in keys


def test_coverage_and_missing():
    r = check(JOB, RESUME)
    assert r.coverage >= 60
    assert "transaction monitoring" in r.missing


def test_untraced_number_is_flagged():
    r = check(JOB, RESUME)
    assert r.untraced_lines == ["- Handled 40 complaints a day."]


def test_traced_numbers_pass():
    r = check(JOB, RESUME.replace("- Handled 40 complaints a day.\n", ""))
    assert r.untraced_lines == []
    assert r.ok


def test_layout_problems():
    bad = RESUME.replace("## Education", "| a | b |\n|---|---|\n![me](me.png)\n## Nothing")
    r = check(JOB, bad)
    joined = " ".join(r.layout_issues)
    assert "table" in joined and "image" in joined and "education" in joined


def test_exit_code(tmp_path):
    job = tmp_path / "j.txt"; job.write_text(JOB)
    res = tmp_path / "r.md"; res.write_text(RESUME)
    assert main([str(job), str(res)]) == 1          # untraced number
    res.write_text(RESUME.replace("- Handled 40 complaints a day.\n", ""))
    assert main([str(job), str(res), "--min", "50"]) == 0
    assert main([str(job), str(res), "--min", "99"]) == 1
