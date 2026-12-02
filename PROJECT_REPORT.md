# NetPulse Implementation Report

## Repository structure

- `app/`: FastAPI entry point, configuration, SQLAlchemy model, repository, service, schemas, routing, logging, and request-ID middleware
- `scripts/`: idempotent 15-device database seeding
- `tests/`: isolated SQLite API and seeding tests
- `frontend/`: React, TypeScript, Vite dashboard and API proxy
- `netpulse.db`: local persistent SQLite database generated/updated by the seed script and excluded from Git
- `evidence/`: captured dashboard screenshots

## Backend enhancements

`GET /devices` returns the existing JSON list shape and supports `status`, `device_type`, `search`, `limit`, and `offset` together. The repository performs case-insensitive name/IP search, orders by the string `device_id`, and applies pagination after ordering. FastAPI validates limits from 1 through 100 and non-negative offsets. Offset without limit uses `DEFAULT_PAGE_SIZE`.

Device IDs are UUID-compatible strings. CORS permits the Vite development origins, while logging and incoming/generated `X-Request-ID` values are preserved. The default SQLite path is anchored to the repository root, so scripts and servers do not depend on their launch directory.

## Database seeding

`scripts/seed_devices.py` inserts only demo rows whose IP addresses are absent. Each run checks stable IP keys, commits as one transaction, closes its session, and prints inserted/skipped totals. Existing matching and unrelated records are never overwritten or deleted.

Verified real database results:

- First usable seed: `Inserted: 15`, `Skipped: 0`
- Repeated seed: `Inserted: 0`, `Skipped: 15`

## Frontend integration

The dashboard fetches `/devices` through the Vite proxy. A typed `Device` contract reflects the actual API response, summary cards derive their values from fetched records, and the inventory table displays UUID IDs, names, types, addresses, and status badges. Loading, empty, and error states do not use fallback device data.

## Verification

- Backend: `14 passed`, `0 failed`, `0 skipped` using `python -m pytest -q`
- Live API: 15 devices, 11 online, 4 offline
- Live filters: 4 offline, 5 routers, 2 Cisco matches
- Live pagination: 5 records for `limit=5&offset=5`
- Live validation: `limit=101` returns HTTP 422
- Idempotency: repeat run inserted 0 and skipped 15
- Frontend: `npm run build` completed successfully
- Browser: populated dashboard rendered at desktop/mobile sizes; 390px check reported 3 cards and 15 rows without page-level horizontal overflow

## Run the application

Backend:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_devices.py
python -m uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`; API documentation is at `http://127.0.0.1:8000/docs`.

## Limitations

The local database and generated frontend output are intentionally ignored. Re-run the seed script after cloning to create the 15 demo records. A Starlette/FastAPI dependency deprecation warning appears during pytest but does not affect the 14 passing tests.
