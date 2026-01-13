@echo off
echo Starting CricketSense...

echo Starting Backend...
start "Backend" cmd /k "cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 5

echo Starting Frontend...
start "Frontend" cmd /k "cd frontend && npm start"

echo CricketSense is starting up!
echo Frontend: http://localhost:3000
echo Backend: http://localhost:8000
pause