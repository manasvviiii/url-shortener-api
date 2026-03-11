from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import secrets
from fastapi.responses import RedirectResponse

from ..database import SessionLocal
from .. import models, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def generate_short_code():
    return secrets.token_urlsafe(4)


@router.post("/shorten")
def shorten_url(url: schemas.URLCreate, db: Session = Depends(get_db)):

    code = generate_short_code()

    new_url = models.URL(
        original_url=url.url,
        short_code=code
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return {
        "short_url": f"http://127.0.0.1:8000/{code}"
    }


@router.get("/{code}")
def redirect_url(code: str, db: Session = Depends(get_db)):

    url = db.query(models.URL).filter(models.URL.short_code == code).first()

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(url.original_url)