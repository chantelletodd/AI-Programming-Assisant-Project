#!/bin/bash
echo "==================================================="
echo "     Starting Socratic AI Tutor (Mac/Linux Setup)  "
echo "==================================================="

# Start backend in the background
echo "[1/2] Setting up the Python Backend..."
(cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python3 app.py) &

# Start frontend in the foreground
echo "[2/2] Setting up the Vue Frontend..."
(cd frontend && npm install && npm run dev)