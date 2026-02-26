from pydantic import BaseModel
from typing import List, Optional

class Profile(BaseModel):
    name: str
    email: str
    phone: str
    location: str
    target_roles: List[str]
    skills: List[str]
    preferred_locations: List[str]
    min_salary: Optional[int] = None
    max_salary: Optional[int] = None

class JobAnalyzeRequest(BaseModel):
    url: str

class JobInfo(BaseModel):
    title: str
    company: str
    location: Optional[str] = None
    description: str

class JobAnalyzeResponse(BaseModel):
    job: JobInfo
    fit_score: int
    reasons: List[str]
