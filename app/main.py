from fastapi import FastAPI
from app.api import profile, jobs
from app.core.config import settings

app = FastAPI(title=settings.app_name)

app.include_router(profile.router)
app.include_router(jobs.router)

@app.get("/")
def root():
    return {"message": "Job Agent API running"}
