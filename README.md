# Password Safety AI — Multi-Agent Prototype

An educational prototype that coordinates several focused services to review password-safety **hints** and provide policy-aware guidance. Built for the IT3041 Agentic AI coursework.

> **Scope:** This is a demonstrator, not a password manager, breach-detection service, or production-ready security scanner.

## Architecture

A **Coordinator** service orchestrates four agents over HTTP:

| Service | Purpose | Local port |
| --- | --- | --- |
| Coordinator | Request orchestration and combined response | 8000 |
| Audit | Strength and pattern checks; breach-risk prototype | 8001 |
| Educator | Password-safety guidance and retrieval-oriented content | 8002 |
| Policy | Configurable rules from `configs/policy.yaml` | 8003 |
| Privacy | Sanitization and privacy-related handling | 8004 |

## Stack

**Python**, **FastAPI**, **Pydantic**, **Uvicorn**, and supporting analysis/configuration libraries. The repository includes service modules, local configuration, sample retrieval materials, tests, and a frontend directory.

## Local setup

Use **Python 3.11+** where possible:

```bash
git clone https://github.com/AjaniyaSri/password-safety-AI.git
cd password-safety-AI
python -m venv .venv
```

Activate the virtual environment for your operating system, then install dependencies:

```bash
pip install -r requirements.txt
```

Run each service in a separate terminal:

```bash
uvicorn services.audit.main:app --reload --port 8001
uvicorn services.educator.main:app --reload --port 8002
uvicorn services.policy.main:app --reload --port 8003
uvicorn services.privacy.main:app --reload --port 8004
uvicorn services.coordinator.main:app --reload --port 8000
```

Use only **dummy hints**, never a real password, while testing. Example API request:

```bash
curl -X POST http://localhost:8000/check -H "Authorization: Bearer dev-key" -H "Content-Type: application/json" -d '{"password_hint":"example demo phrase","telemetry_ok":false}'
```

The `dev-key` shown here is for local prototype use only; it is not suitable authentication for a deployed application.

## Structure

```text
services/   Coordinator, Audit, Educator, Policy, Privacy
configs/    Policy configuration
ir/         Retrieval-oriented resources
docs/       Architecture and project documentation
tests/      Test files
frontend/   Frontend source
```

## Limitations and future improvements

Some advanced capabilities are placeholders or stubs rather than full implementations. In particular, breach-risk signals and retrieval/LLM behaviour should not be described as independently verified security checks. Production use would require reviewed authentication, HTTPS, rate limiting, secrets management, privacy assessment, and security testing.

## Author

**Ajaniya Sri** — [GitHub](https://github.com/AjaniyaSri) · [Portfolio](https://sris-portfolio-six.vercel.app)
