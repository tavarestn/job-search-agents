"""Check a tailored resume against a job description before it is sent.

    python scripts/ats_check.py job.txt resume.md            # report
    python scripts/ats_check.py job.txt resume.md --min 70   # exit 1 below 70% coverage
    python scripts/ats_check.py job.txt resume.md --json

Three checks, standard library only:
1. Keyword coverage: terms that matter in the job description (acronyms, domain terms and
   repeated phrases) and whether the resume uses them.
2. ATS-safe layout: tables, images, columns and missing standard sections.
3. Fact trace: every resume line with a number must end with an HTML comment naming the
   PERFIL-BASE fact it comes from, e.g. <!-- R1 -->. Lines without one are flagged, because a
   number nobody can trace back is how invented results slip in.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

STOP = set("""
a o os as um uma uns umas de do da dos das em no na nos nas por para com sem sobre entre e ou que
se sua seu suas seus nosso nossa nossos nossas voce você ser estar ter como mais menos muito muita
the a an and or of to in on for with without by at from as is are be will you your our we this that
these those it its into across within about all any each other such than then can may must should
would could have has had experience experiencia experiência years anos ano year role vaga time team
work working trabalho trabalhar strong forte ability capacidade knowledge conhecimento skills
including incluindo like etc new novo nova using usar uso plus well good great also
""".split())

DOMAIN = {
    "kyc", "kyb", "aml", "cft", "edd", "cdd", "pld", "pld/ft", "sanctions", "sanções", "pep",
    "transaction monitoring", "monitoramento transacional", "due diligence", "fraud", "fraude",
    "compliance", "risk", "risco", "coaf", "bacen", "banco central", "fatf", "gafi", "ofac",
    "sql", "python", "dbt", "snowflake", "databricks", "airflow", "excel", "power bi", "tableau",
    "looker", "spark", "pyspark", "etl", "api", "automation", "automação", "machine learning",
    "llm", "ai", "ia", "rag", "agents", "screening", "onboarding", "investigations", "investigação",
    "sar", "str", "lgpd", "gdpr", "quality assurance", "qa", "controls", "controles", "audit",
    "auditoria", "regulatory", "regulatório", "pix", "crypto", "cripto", "stablecoin",
}

SECTIONS = {
    "experience": ["experience", "experiência", "experiencia", "professional experience"],
    "education": ["education", "formação", "formacao", "educação"],
    "skills": ["skills", "competências", "competencias", "habilidades"],
}


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z0-9][a-z0-9+/#.-]*[a-z0-9+#]|[a-z0-9]", fold(text))


def job_keywords(job: str, top: int = 25) -> list[str]:
    """Terms worth matching: domain glossary hits, acronyms and repeated 1-3 word phrases."""
    folded = fold(job)
    found: Counter[str] = Counter()
    for term in DOMAIN:
        n = len(re.findall(rf"(?<![a-z0-9]){re.escape(fold(term))}(?![a-z0-9])", folded))
        if n:
            found[fold(term)] += n * 3
    for acro in re.findall(r"\b[A-Z][A-Z0-9/]{1,7}\b", job):
        found[fold(acro)] += 2
    toks = [t for t in tokens(job)]
    for n in (1, 2, 3):
        for i in range(len(toks) - n + 1):
            gram = toks[i:i + n]
            if gram[0] in STOP or gram[-1] in STOP or any(len(g) < 3 for g in gram):
                continue
            found[" ".join(gram)] += 1
    ranked = [k for k, v in found.most_common() if v >= 2 and k not in STOP]
    keep: list[str] = []
    for k in ranked:
        if any(k != other and k in re.split(r"[ /]", other) for other in keep) \
                or any(k != other and other in k.split("/") for other in keep):
            continue
        keep.append(k)
        if len(keep) == top:
            break
    return keep


@dataclass
class Report:
    coverage: float
    matched: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    layout_issues: list[str] = field(default_factory=list)
    untraced_lines: list[str] = field(default_factory=list)
    words: int = 0

    @property
    def ok(self) -> bool:
        return not self.layout_issues and not self.untraced_lines


def check(job: str, resume: str, top: int = 25) -> Report:
    keys = job_keywords(job, top)
    folded = fold(resume)
    matched = [k for k in keys if re.search(rf"(?<![a-z0-9]){re.escape(k)}(?![a-z0-9])", folded)]
    missing = [k for k in keys if k not in matched]
    coverage = round(100 * len(matched) / len(keys), 1) if keys else 100.0

    issues = []
    if re.search(r"^\s*\|.*\|\s*$", resume, re.M):
        issues.append("table found: many ATS parsers scramble table cells")
    if re.search(r"!\[[^\]]*\]\(|<img\b", resume, re.I):
        issues.append("image found: ATS cannot read text inside images")
    if re.search(r"<div[^>]+(column|grid)|\\begin\{multicols\}", resume, re.I):
        issues.append("multi-column layout found: use a single column")
    for name, aliases in SECTIONS.items():
        if not any(re.search(rf"^\s*#*\s*{a}\b", folded, re.M) for a in aliases):
            issues.append(f"missing standard section: {name}")
    words = len(tokens(re.sub(r"<!--.*?-->", "", resume)))
    if words > 1100:
        issues.append(f"{words} words: likely over two pages")

    untraced = []
    for line in resume.splitlines():
        body = re.sub(r"<!--.*?-->", "", line)
        if re.search(r"\d", body) and re.match(r"\s*[-*•]\s+", line) \
                and not re.search(r"<!--\s*[A-Z]+\d+(\.\d+)?(\s*,\s*[A-Z]+\d+(\.\d+)?)*\s*-->", line):
            untraced.append(line.strip())
    return Report(coverage, matched, missing, issues, untraced, words)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("job", type=Path)
    ap.add_argument("resume", type=Path)
    ap.add_argument("--min", type=float, default=0, help="minimum keyword coverage (%%)")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = check(a.job.read_text(encoding="utf-8"), a.resume.read_text(encoding="utf-8"), a.top)
    if a.json:
        print(json.dumps({**asdict(r), "ok": r.ok}, ensure_ascii=False, indent=2))
    else:
        print(f"Keyword coverage: {r.coverage}%  ({len(r.matched)}/{len(r.matched) + len(r.missing)})")
        print("Missing:", ", ".join(r.missing) or "-")
        print("Layout:", "; ".join(r.layout_issues) or "ok")
        print("Lines with numbers but no fact ID:", len(r.untraced_lines))
        for line in r.untraced_lines:
            print("  ", line)
    return 0 if r.ok and r.coverage >= a.min else 1


if __name__ == "__main__":
    sys.exit(main())
