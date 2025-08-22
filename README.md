# Password Safety AI — Starter Repo

A minimal, graded-ready multi-agent system for your **IT 3041 Agentic AI** assignment.  
It includes 4 agents (Audit, Educator, Policy, Privacy) and a Coordinator that orchestrates them over HTTP.

## Quick start

1) **Python 3.11+** recommended. Install deps:
```bash
pip install -r requirements.txt
```

2) **Run all services** (each in its own terminal):
```bash
uvicorn services.audit.main:app --reload --port 8001
uvicorn services.educator.main:app --reload --port 8002
uvicorn services.policy.main:app --reload --port 8003
uvicorn services.privacy.main:app --reload --port 8004
uvicorn services.coordinator.main:app --reload --port 8000
```

3) **Try an end‑to‑end check**:
```bash
curl -H "Authorization: Bearer dev-key"      -X POST http://localhost:8000/check      -H "Content-Type: application/json"      -d '{"password_hint":"correct horse battery staple","telemetry_ok":false}'
```

## Project structure
```
password-safety-ai/
├─ frontend/ (optional)
├─ services/
│  ├─ coordinator/  (orchestrates other agents)
│  ├─ audit/        (strength, patterns, breach-risk stub)
│  ├─ educator/     (retrieval + advice)
│  ├─ policy/       (rules from configs/policy.yaml)
│  └─ privacy/      (sanitization/PII redaction)
├─ ir/
│  ├─ best_practices/  (RAG snippets)
│  └─ common_passwords.txt
├─ configs/
│  └─ policy.yaml
├─ tests/
│  └─ test_e2e.py
├─ docs/
│  ├─ architecture.md
│  ├─ sequence-diagram.png (add your own)
│  └─ commercialization.md
└─ README.md
```

## Notes
- Never store raw passwords. The system treats inputs as **hints** and uses ephemeral processing.
- Replace the LLM stub in Educator with your preferred model if desired.
- Add rate‑limiting, HTTPS, and secrets management for deployment.
