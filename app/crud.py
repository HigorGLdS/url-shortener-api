from sqlalchemy.orm import Session
from . import models, utils


def create_short_url(db: Session, original_url: str, expires_at=None):
    short_code = utils.generate_short_code()

    db_url = models.URL(
        original_url=str(original_url),
        short_code=short_code,
        expires_at=expires_at
    )

    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return db_url


def get_url_by_code(db: Session, short_code: str):
    return db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()
