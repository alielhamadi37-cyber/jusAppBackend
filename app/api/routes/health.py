from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter()


@router.get("/health")
def health_check(db: Session = Depends(get_db)):
    """Vérifie que l'API fonctionne et que la base PostgreSQL est joignable."""
    db.execute(text("SELECT 1"))
    return {
        "status": "ok",
        "service": "JuiceLab API",
        "database": "connected",
    }
