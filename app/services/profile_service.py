from typing import Optional
from app.models.schemas import Profile

_current_profile: Optional[Profile] = None

def save_profile(profile: Profile) -> Profile:
    global _current_profile
    _current_profile = profile
    return _current_profile

def get_profile() -> Optional[Profile]:
    return _current_profile
