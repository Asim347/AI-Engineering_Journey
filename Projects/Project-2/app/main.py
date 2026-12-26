from fastapi import FastAPI, Depends
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import engine, Base, SessionLocal
from app.models.job import Job
from app.schemas.job import TranslationJob

app = FastAPI(title="Translation Job API")

# Create database tables
Base.metadata.create_all(bind=engine)


# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to Translation Job API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/jobs")
def create_job(job: TranslationJob, db: Session = Depends(get_db)):

    new_job = Job(
        text=job.text,
        target_language=job.target_language,
        status="pending"
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {
        "message": "Translation job created successfully",
        "job": {
            "id": new_job.id,
            "text": new_job.text,
            "target_language": new_job.target_language,
            "status": new_job.status
        }
    }


@app.get("/jobs")
def get_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()

from fastapi import HTTPException

@app.get("/jobs/{job_id}")
def get_job(job_id: int, db: Session = Depends(get_db)):

    job = db.query(Job).filter(Job.id == job_id).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job