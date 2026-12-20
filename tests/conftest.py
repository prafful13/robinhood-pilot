from __future__ import annotations

import os

# Prevent keychain access and real postgres connections during unit tests.
# db/database.py calls _get_db_url() at module import time; setting DB_URL
# short-circuits the keychain lookup and points SQLAlchemy at an in-memory
# SQLite DB (which is never used since tests patch SessionLocal anyway).
os.environ.setdefault("DB_URL", "sqlite:///:memory:")
