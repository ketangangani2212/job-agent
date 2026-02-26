from fastapi import APIRouter, HTTPException
from app.models.schemas import JobAnalyzeRequest, JobAnalyzeResponse
from playwright_adapter.fetch_page import fetch_page_content
from app.services.job_parser import parse_job_from_html
from app.services.fit_scorer import score_fit
from app.services.profile_service import get_profile

router = APIRouter(prefix="/job", tags=["job"])

@router.post("/analyze", response_model=JobAnalyzeResponse)
def analyze_job(req: JobAnalyzeRequest):
    if not get_profile():
        raise HTTPException(status_code=400, detail="Profile not set. Set /profile first.")
    html = fetch_page_content(req.url)
    job = parse_job_from_html(req.url, html)
    fit_score, reasons = score_fit(job)
    return JobAnalyzeResponse(job=job, fit_score=fit_score, reasons=reasons)
