from fastapi import FastAPI
from pydantic import BaseModel
import yaml

app = FastAPI(title="Policy Agent")
POLICY = yaml.safe_load(open("configs/policy.yaml"))

class PolicyIn(BaseModel):
    password_hint: str

@app.post("/policy/check")
def policy_check(inp: PolicyIn):
    s = inp.password_hint or ""
    violations = []
    if len(s) < POLICY.get("min_length", 12):
        violations.append(f"min_length:{POLICY.get('min_length', 12)}")
    if POLICY.get("require_passphrase", False) and len(s.split()) < 3:
        violations.append("passphrase_required")
    low = s.lower()
    if any(t in low for t in POLICY.get("deny_terms", [])):
        violations.append("deny_terms")
    return {"pass": len(violations)==0, "violations": violations}
