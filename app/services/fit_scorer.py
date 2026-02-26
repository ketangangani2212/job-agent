from typing import List, Tuple
from app.models.schemas import JobInfo
from app.services.profile_service import get_profile

def score_fit(job: JobInfo) -> Tuple[int, List[str]]:
    profile = get_profile()
    if not profile:
        return 0, ["No profile set yet."]
    reasons: List[str] = []
    score = 50

    text = (job.title + " " + job.description).lower()
    matched_skills = [s for s in profile.skills if s.lower() in text]
    if matched_skills:
        score += min(40, len(matched_skills) * 5)
        reasons.append(f"Matched skills: {', '.join(matched_skills)}")

    if any(loc.lower() in text for loc in profile.preferred_locations):
        score += 5
        reasons.append("Job seems to match preferred locations.")

    score = max(0, min(100, score))
    if score < 60:
        reasons.append("Score is low; might not be a strong match.")
    else:
        reasons.append("Score is good; likely a decent match.")
    return score, reasons
