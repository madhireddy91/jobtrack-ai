from datetime import date
from typing import Optional
from sqlmodel import SQLModel, Field


class ApplicationBase(SQLModel):
    company: str
    role: str
    location: Optional[str] = None
    url: Optional[str] = None
    applied_date: Optional[date] = None
    status: str = "Saved"
    cv_version: Optional[str] = None
    job_description: Optional[str] = None
    skills: Optional[str] = None
    years_required: Optional[str] = None
    german_level: Optional[str] = None
    notes: Optional[str] = None


class Application(ApplicationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationUpdate(SQLModel):
    company: Optional[str] = None
    role: Optional[str] = None
    location: Optional[str] = None
    url: Optional[str] = None
    applied_date: Optional[date] = None
    status: Optional[str] = None
    cv_version: Optional[str] = None
    job_description: Optional[str] = None
    skills: Optional[str] = None
    years_required: Optional[str] = None
    german_level: Optional[str] = None
    notes: Optional[str] = None
