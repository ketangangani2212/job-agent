from fastapi import APIRouter, HTTPException
from app.models.schemas import Profile
from app.services.profile_service import save_profile, get_profile

router = APIRouter(prefix="/profile", tags=["profile"])

@router.post("", response_model=Profile)
def set_profile(profile: Profile):
    return save_profile(profile)

@router.get("", response_model=Profile)
def read_profile():
    profile = get_profile()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not set")
    return profile
