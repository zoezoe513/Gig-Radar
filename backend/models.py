from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    requirements = Column(Text) # Text representing requirements to match against
    location = Column(String)
    salary = Column(String)
    posted_by = Column(String) # E.g., 'Boss' username or company name
    job_url = Column(String, unique=True, index=True, nullable=True) # Added for scraper deduplication

    applications = relationship("Application", back_populates="job")

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    applicant_name = Column(String)
    resume_text = Column(Text)
    match_score = Column(Float) # Similarity score calculated by our AI engine

    job = relationship("Job", back_populates="applications")
