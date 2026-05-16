from pydantic import BaseModel
from typing import List, Optional

class JobBase(BaseModel):
    title: str
    description: str
    requirements: str
    location: str
    salary: str
    posted_by: str

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int

    class Config:
        from_attributes = True

class JobMatchResponse(JobResponse):
    match_score: float

class ApplicationBase(BaseModel):
    job_id: int
    applicant_name: str
    resume_text: str

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationResponse(ApplicationBase):
    id: int
    match_score: float

    class Config:
        from_attributes = True

class MatchRequest(BaseModel):
    resume_text: str
