from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI(title="Educator Agent")

docs = []
paths = list(Path("ir/best_practices").glob("*.txt")) + list(Path("ir/best_practices").glob("*.md"))
for p in paths:
    try:
        docs.append(p.read_text())
    except Exception:
        pass

if not docs:
    docs = ["Use long passphrases, avoid reuse, enable MFA."]

vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(docs)

class EducatorIn(BaseModel):
    audit: dict

def llm_summarize(context: str, audit: dict) -> str:
    # Stubbed "LLM"—replace with any model API call if desired.
    patterns = ", ".join(audit.get("weak_patterns", [])) or "no obvious weak patterns"
    score = audit.get("score", "?")
    return (
        f"Your strength score is {score}. I noticed {patterns}. "
        "Use a 5+ word passphrase with uncommon connectors and a rare word. "
        "Avoid dictionary nouns and repeated digits. Enable MFA and never reuse passwords."
    )

@app.post("/educator/advise")
def advise(inp: EducatorIn):
    query = " ".join(inp.audit.get("weak_patterns", [])) + " password best practices passphrase"
    qv = vectorizer.transform([query])
    sims = cosine_similarity(qv, X).ravel()
    top_idx = sims.argsort()[-3:][::-1]
    retrieved = [docs[i][:400] for i in top_idx]
    advice = llm_summarize("\n".join(retrieved), inp.audit)
    return {"advice": {"summary": advice, "citations": [f"doc_{i}" for i in top_idx]}}
