# AGENTS.md — RinKaname/global-career-sim

> Migrated from Google Jules memories for Google Antigravity.

## Build, Run & Test

- Backend tests are written with pytest and can be run with python -m pytest backend/test_main.py.
- Frontend dependencies are managed with npm and can be installed with npm install in the frontend directory.
- The user wants to build a web-based life simulation game.
- Backend dependencies are managed with pip and can be installed with pip install -r requirements.txt (or similar).
- The project uses a React frontend with Vite and a Python FastAPI backend.

## Architecture & Project Notes

- The backend is in a directory named backend and the frontend is in a directory named frontend.
- The backend uses FastAPI and the frontend uses React with TypeScript.
- The backend can be run with uvicorn backend.main:app --host 0.0.0.0 --port 8000.
