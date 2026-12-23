"""Shared pytest configuration ensuring database tables and a test user exist."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

os.environ.setdefault("ENV", "test")

import pytest
from src.rag.db.database import Base, SessionLocal, engine
from src.rag.db.models import Tenant, User, UserRole
from src.rag.db.auth import hash_password


@pytest.fixture(scope="session", autouse=True)
def _ensure_test_db_schema():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(User).first() is None:
            tenant = db.query(Tenant).filter(Tenant.id == "test-tenant-default").first()
            if tenant is None:
                tenant = Tenant(id="test-tenant-default", name="Test Tenant")
                db.add(tenant)
                db.flush()
            user = User(
                id="test-user-default",
                tenant_id=tenant.id,
                email="test@enterprise.rag",
                hashed_password=hash_password("test-password"),
                role=UserRole.MEMBER.value,
            )
            db.add(user)
            db.commit()
    finally:
        db.close()
    yield
