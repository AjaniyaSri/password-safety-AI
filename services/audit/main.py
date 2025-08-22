from fastapi import FastAPI
from pydantic import BaseModel, field_validator
import math, re, pathlib

app = FastAPI(title="Audit Agent")

COMMON = set()
common_path = pathlib.Path("ir/common_passwords.txt")
if common_path.exists():
    COMMON = set(common_path.read_text().splitlines())

class AuditIn(BaseModel):
    password_hint: str
    telemetry_ok: bool = False

    @field_validator("password_hint")
    @classmethod
    def non_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("password_hint required")
        return v

def shannon_entropy(s: str) -> float:
    from collections import Counter
    counts = Counter(s)
    n = max(len(s), 1)
    return -sum((c/n) * math.log2(c/n) for c in counts.values())

def detect_patterns(s: str):
    pats = []
    low = s.lower()
    if low in COMMON:
        pats.append("common_password")
    if re.search(r"(.)\1{2,}", s):  # aaa
        pats.append("repeated_chars")
    if re.search(r"\d{4,}", s):
        pats.append("digit_run")
    if re.search(r"(password|qwerty|admin|login)", low):
        pats.append("banned_terms")
    if re.search(r"(1234|0000|1111)", s):
        pats.append("trivial_sequence")
    return pats

def score_strength(entropy_bits: float, length: int, patterns: list[str]) -> int:
    base = 1 if length < 8 else 2 if length < 12 else 3 if length < 16 else 4
    if entropy_bits > 55: base = min(4, base + 1)
    if "common_password" in patterns: base = max(0, base - 2)
    if len(patterns) >= 2: base = max(0, base - 1)
    return base

@app.post("/audit/check")
def audit_check(inp: AuditIn):
    s = inp.password_hint.strip()
    entropy_bits = shannon_entropy(s) * len(s)
    patterns = detect_patterns(s)
    score = score_strength(entropy_bits, len(s), patterns)
    breach_risk = "low" if score >= 3 and "common_password" not in patterns else "elevated"
    return {
        "score": score,
        "entropy_bits": round(entropy_bits, 2),
        "weak_patterns": patterns,
        "breach_risk": breach_risk,
        "notes": "Prefer a long passphrase with uncommon connectors and at least one rare word."
    }
