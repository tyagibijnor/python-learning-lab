
import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from the repository root
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Project paths
PROJECT_ROOT = Path(
    os.getenv("PROJECT_ROOT", str(BASE_DIR))
).expanduser().resolve()

DATA_ROOT = Path(
    os.getenv("DATA_ROOT", str(PROJECT_ROOT / "data"))
).expanduser().resolve()

# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "database": os.getenv("DB_NAME", ""),
    "user": os.getenv("DB_USER", ""),
    "password": os.getenv("DB_PASSWORD", ""),
}

# API configuration
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

