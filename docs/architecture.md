# Architecture
- Coordinator orchestrates 4 agents over HTTP (JSON).
- Agents: Audit, Educator (RAG + LLM stub), Policy (YAML rules), Privacy (PII redaction).
- Security: API key in header (demo), input validation, no storage of raw passwords.
- Responsible AI: data minimization, explainability (citations), user control (telemetry_ok flag).
