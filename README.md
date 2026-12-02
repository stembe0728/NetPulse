# NetPulse

NetPulse is a FastAPI and React dashboard for viewing and searching a persistent SQLite network-device inventory.

## Project structure

- `app/`: FastAPI application, database, models, schemas, repositories, services, and routes
- `scripts/`: repeatable SQLite seed script
- `tests/`: backend API and seeding tests
- `frontend/`: React + TypeScript + Vite dashboard
- `netpulse.db`: local SQLite database (created on first use)

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_devices.py
python -m uvicorn app.main:app --reload
```

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` for the dashboard and `http://127.0.0.1:8000/docs` for Swagger UI.

## Verify

```bash
python -m pytest -q
python scripts/seed_devices.py
cd frontend && npm run build
```

The seed script identifies devices by IP address and can be run repeatedly without duplicating demo records.
