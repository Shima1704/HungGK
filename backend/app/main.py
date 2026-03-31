from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, crud, schemas
import os

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/about")
def about():
    return {
        "name": "YOUR NAME",
        "mssv": "YOUR MSSV",
        "class": "YOUR CLASS"
    }

@app.get("/api/items")
def read_items(db: Session = Depends(get_db)):
    return crud.get_items(db)

@app.post("/api/items")
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    return crud.create_item(db, item.name)