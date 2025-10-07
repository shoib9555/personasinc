from fastapi import APIRouter
from ..services.ai_matcher import match_teams

router = APIRouter(prefix="/match", tags=["match"])

# For now, accept a dummy list of users; later, fetch from DB by event/cohort.
@router.post("")
def compute_match(payload: dict):
    users = payload.get("users", [])
    team_size = payload.get("team_size", 4)
    return match_teams(users, team_size=team_size)
