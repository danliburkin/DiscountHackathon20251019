@echo off
REM Start Recon-AI Backend Server
echo ============================================================
echo Starting Recon-AI Backend Server
echo ============================================================
echo.
echo Server will be available at:
echo   - API: http://localhost:8000
echo   - Docs: http://localhost:8000/api/docs
echo.
echo Press Ctrl+C to stop the server
echo.
echo ============================================================
echo.

uvicorn main:app --reload --port 8000

