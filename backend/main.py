from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
print("DATABASE_URL:", DATABASE_URL)  # Debugging

# SQLAlchemy setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Idea(Base):
    __tablename__ = "ideas"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()

# CORS middleware for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, OPTIONS
    allow_headers=["*"],
)

# Pydantic schema
class IdeaIn(BaseModel):
    content: str

# Routes
@app.get("/api/ideas")
def get_ideas():
    db = SessionLocal()
    try:
        return db.query(Idea).all()
    finally:
        db.close()

@app.post("/api/ideas")
def add_idea(idea: IdeaIn):
    db = SessionLocal()
    try:
        new = Idea(content=idea.content)
        db.add(new)
        db.commit()
        db.refresh(new)
        return {"status": "ok", "id": new.id}
    finally:
        db.close()
