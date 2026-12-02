# NetPulse Workspace Instructions

- Preserve the FastAPI, SQLAlchemy, SQLite, React, TypeScript, and Vite architecture.
- Keep `GET /devices` as a JSON list endpoint with filtering, search, ordering, and pagination in the repository layer.
- Treat device IDs as opaque strings and do not rewrite existing values.
- Keep `scripts/seed_devices.py` idempotent by identifying demo records by IP address.
- Do not delete or reset `netpulse.db`, hardcode dashboard records, or add another database system.
- Run `python -m pytest -q` and `npm run build` after relevant changes.
