@echo off
echo Starting Password Safety AI Services...

REM Start each service in a new command window
start "Audit Agent" cmd /k "uvicorn services.audit.main:app --reload --port 8001"
start "Educator Agent" cmd /k "uvicorn services.educator.main:app --reload --port 8002"
start "Policy Agent" cmd /k "uvicorn services.policy.main:app --reload --port 8003"
start "Privacy Agent" cmd /k "uvicorn services.privacy.main:app --reload --port 8004"
start "Coordinator" cmd /k "uvicorn services.coordinator.main:app --reload --port 8000"

echo.
echo All services started in separate windows!
echo.
echo Services running on:
echo   - Audit Agent: http://localhost:8001
echo   - Educator Agent: http://localhost:8002
echo   - Policy Agent: http://localhost:8003
echo   - Privacy Agent: http://localhost:8004
echo   - Coordinator: http://localhost:8000
echo.
echo Frontend: file:///%CD%/frontend/index.html
echo.
pause
