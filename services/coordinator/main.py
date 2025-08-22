from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx

API_KEY = "dev-key"  # demo only; use env var in production
PORTS = {"privacy":8004, "audit":8001, "policy":8003, "educator":8002}

app = FastAPI(title="Coordinator")

# Add CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CheckIn(BaseModel):
    password_hint: str
    telemetry_ok: bool = False

def auth_or_403(authorization: str|None):
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(status_code=403, detail="Forbidden")

@app.post("/check")
async def check(inp: CheckIn, authorization: str | None = Header(default=None)):
    auth_or_403(authorization)

    async with httpx.AsyncClient(timeout=10) as client:
        priv = (await client.post(f"http://localhost:{PORTS['privacy']}/privacy/sanitize",
                                  json={"text": inp.password_hint})).json()

        audit = (await client.post(f"http://localhost:{PORTS['audit']}/audit/check",
                                   json={"password_hint": inp.password_hint,
                                         "telemetry_ok": inp.telemetry_ok})).json()

        policy = (await client.post(f"http://localhost:{PORTS['policy']}/policy/check",
                                    json={"password_hint": inp.password_hint})).json()

        advice = (await client.post(f"http://localhost:{PORTS['educator']}/educator/advise",
                                    json={"audit": audit})).json()

    return {"policy": policy, "audit": audit, "advice": advice.get("advice", {}), "privacy": priv}
