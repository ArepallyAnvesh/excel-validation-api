
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import engine, Base, get_db
from app import models

from app.routes.upload import router as upload_router
from app.routes.records import router as records_router

app = FastAPI(title="Intelligent Excel Data Validation API",version="1.0.0")



# Create database tables
Base.metadata.create_all(bind=engine)

app.include_router(upload_router)
app.include_router(records_router)

@app.get("/")
def home():
    return {
        "message": "Excel Validation API is running"
    }


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "message": "MySQL connected successfully"
    }
