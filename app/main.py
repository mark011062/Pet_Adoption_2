# app/main.py
from fastapi import FastAPI

from app.db import Base, engine
from app.routers import animals as animals_router
from app.routers import stats as stats_router
from app import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pet Adoption Warehouse API")

app.include_router(animals_router.router)
app.include_router(stats_router.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
