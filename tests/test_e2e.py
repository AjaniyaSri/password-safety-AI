import requests

def test_e2e():
    r = requests.post("http://localhost:8000/check",
                      headers={"Authorization":"Bearer dev-key"},
                      json={"password_hint":"qwerty1234","telemetry_ok":False})
    assert r.status_code == 200
    j = r.json()
    assert "audit" in j and "policy" in j and "advice" in j and "privacy" in j
