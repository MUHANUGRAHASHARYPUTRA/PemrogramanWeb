from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List

# --- KONFIGURASI DATABASE ---
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- MODEL DATABASE (SQLAlchemy) ---
class ItemModel(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)

# Membuat tabel di database
Base.metadata.create_all(bind=engine)

# --- SCHEMA VALIDASI (Pydantic) ---
class ItemSchema(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        from_attributes = True # Mengizinkan Pydantic membaca model SQLAlchemy

# --- DEPENDENCY ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- APLIKASI FASTAPI ---
app = FastAPI()

@app.get("/items/", response_model=List[ItemSchema])
def read_items(db: Session = Depends(get_db)):
    """Mengambil semua item dari database."""
    items = db.query(ItemModel).all()
    return items

@app.get("/items/{item_id}", response_model=ItemSchema)
def read_item(item_id: int, db: Session = Depends(get_db)):
    """Mengambil satu item berdasarkan ID."""
    item = db.query(ItemModel).filter(ItemModel.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return item