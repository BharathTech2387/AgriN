# RegenRoute AI — Working Hackathon Prototype

## What is included
- `frontend/index.html`: responsive glassmorphism-style dashboard with farm profile, regeneration metrics, route planner, climate scenario simulator and backend integration.
- `backend/main.py`: FastAPI backend with transparent optimization logic and REST API.
- `backend/requirements.txt`: Python dependencies.

## Run locally

### 1. Start backend
Windows PowerShell:
```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Start frontend
Open `frontend/index.html` in a browser.

For a more reliable local server:
```powershell
cd frontend
python -m http.server 5500
```
Then open `http://localhost:5500`.

The frontend calls:
`POST http://localhost:8000/api/route`

## API example

POST `/api/route`

```json
{
  "farm_size": 5,
  "soil_health": 62,
  "water_stress": 52,
  "crop_diversity": 35,
  "rainfall_reduction": 25,
  "budget": 30000
}
```

The API returns a regeneration score, reasoning and a staged route.

## Important
This is a hackathon decision-support prototype. The optimization logic is intentionally transparent and deterministic so judges can inspect it. For a production version, replace/augment it with validated agronomic datasets, local soil tests, satellite/weather APIs, uncertainty estimates and expert review.
