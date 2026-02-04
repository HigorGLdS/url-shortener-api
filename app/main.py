from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from . import models, database, schemas, crud
from .redis_client import redis_client
from datetime import datetime, timezone

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_rate_limit(ip: str):
    key = f"rate_limit:{ip}"
    current = redis_client.get(key)

    if current and int(current) >= 100:
        raise HTTPException(status_code=429, detail="Too many requests")

    redis_client.incr(key)
    redis_client.expire(key, 60)


@app.post("/shorten", response_model=schemas.URLResponse)
def shorten_url(url: schemas.URLCreate, db: Session = Depends(get_db)):
    db_url = crud.create_short_url(db, url.url, url.expires_at)

    return {
        "short_url": f"http://localhost:8000/{db_url.short_code}"
    }


@app.get("/{short_code}")
def redirect(
    short_code: str,
    request: Request,
    db: Session = Depends(get_db)
):
    # 🔥 1️⃣ Rate limit primeiro
    check_rate_limit(request.client.host)

    # 🔥 2️⃣ Cache
    cached_url = redis_client.get(short_code)
    if cached_url:
        return RedirectResponse(cached_url)

    # 🔥 3️⃣ Banco
    db_url = crud.get_url_by_code(db, short_code)

    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")

    # 🔥 4️⃣ Verificar expiração
    if db_url.expires_at and db_url.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=410, detail="Link expired")

    # 🔥 5️⃣ Salvar no cache
    redis_client.set(short_code, db_url.original_url, ex=3600)

    # 🔥 6️⃣ Registrar evento
    event = models.ClickEvent(
        short_code=short_code,
        user_agent=request.headers.get("user-agent"),
        ip_address=request.client.host
    )

    db.add(event)
    db_url.clicks += 1
    db.commit()

    return RedirectResponse(db_url.original_url)


@app.get("/analytics/{short_code}")
def analytics(short_code: str, db: Session = Depends(get_db)):

    url = crud.get_url_by_code(db, short_code)

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    total_clicks = db.query(models.ClickEvent).filter(
        models.ClickEvent.short_code == short_code
    ).count()

    return {
        "original_url": url.original_url,
        "total_clicks": total_clicks,
        "created_at": url.created_at
    }
