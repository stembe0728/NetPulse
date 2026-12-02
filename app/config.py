import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATABASE_URL = f"sqlite:///{PROJECT_ROOT / 'netpulse.db'}"

DATABASE_URL = os.getenv("NETPULSE_DATABASE_URL", DEFAULT_DATABASE_URL)
DEFAULT_PAGE_SIZE = int(os.getenv("NETPULSE_DEFAULT_PAGE_SIZE", "100"))
LOG_LEVEL = os.getenv("NETPULSE_LOG_LEVEL", "INFO").upper()
ALLOWED_ORIGINS = ["http://localhost:5173", "http://127.0.0.1:5173"]
