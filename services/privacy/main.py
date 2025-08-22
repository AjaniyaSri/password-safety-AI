from fastapi import FastAPI
from pydantic import BaseModel
import re

app = FastAPI(title="Privacy Agent")

PII_PATTERNS = [
    (re.compile(r"\b\d{9,16}\b"), "[REDACTED_DIGITS]"),
    (re.compile(r"\b[\w\.-]+@[\w\.-]+\.\w+\b"), "[REDACTED_EMAIL]"),
]

class PrivacyIn(BaseModel):
    text: str

@app.post("/privacy/sanitize")
def sanitize(inp: PrivacyIn):
    t = inp.text or ""
    redacted = t
    for rx, tag in PII_PATTERNS:
        redacted = rx.sub(tag, redacted)
    return {"sanitized": redacted, "pii_redacted": redacted != t}
