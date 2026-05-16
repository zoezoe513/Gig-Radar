from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db
from matcher import calculate_match_scores

# Create the database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gig-Radar API")

# Configure CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Gig-Radar API"}

@app.post("/jobs/", response_model=schemas.JobResponse)
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db)):
    db_job = models.Job(**job.model_dump())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

@app.get("/jobs/", response_model=List[schemas.JobResponse])
def read_jobs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    jobs = db.query(models.Job).offset(skip).limit(limit).all()
    return jobs

@app.post("/match/", response_model=List[schemas.JobMatchResponse])
def match_resume(request: schemas.MatchRequest, db: Session = Depends(get_db)):
    jobs = db.query(models.Job).all()
    if not jobs:
        return []
    
    # Use our AI matching engine
    match_results = calculate_match_scores(request.resume_text, jobs)
    
    response_data = []
    for result in match_results:
        job = result["job"]
        score = result["match_score"]
        # Convert SQLAlchemy object to dictionary for Pydantic
        job_dict = {
            "id": job.id,
            "title": job.title,
            "description": job.description,
            "requirements": job.requirements,
            "location": job.location,
            "salary": job.salary,
            "posted_by": job.posted_by,
            "match_score": score
        }
        response_data.append(job_dict)
        
    return response_data

@app.post("/apply/", response_model=schemas.ApplicationResponse)
def apply_for_job(application: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    # Verify job exists
    job = db.query(models.Job).filter(models.Job.id == application.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    # Calculate match score again to store it
    match_results = calculate_match_scores(application.resume_text, [job])
    score = match_results[0]["match_score"] if match_results else 0.0
    
    db_application = models.Application(
        job_id=application.job_id,
        applicant_name=application.applicant_name,
        resume_text=application.resume_text,
        match_score=score
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

# Add a route to get applications (for Boss portal simulation)
@app.get("/applications/", response_model=List[schemas.ApplicationResponse])
def read_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    applications = db.query(models.Application).offset(skip).limit(limit).all()
    return applications
