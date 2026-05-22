@echo off
echo ===================================================
echo     Starting Socratic AI Tutor (Windows Setup)
echo ===================================================

echo [1/2] Setting up the Python Backend...
start cmd /k "cd backend && python -m venv venv && call venv\Scripts\activate && pip install -r requirements.txt && python app.py"

echo [2/2] Setting up the Vue Frontend...
start cmd /k "cd frontend && npm install && npm run dev"

echo Setup complete! Both servers are launching in separate windows.
pause