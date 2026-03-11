from fastapi import APIRouter

from app.api.deps import DbSession
from app.schemas.leaderboard import LeaderboardEntryResponse, LeaderboardResponse
from app.services.leaderboard_service import LeaderboardService

router = APIRouter()


@router.get("", response_model=LeaderboardResponse)
def leaderboard(db: DbSession) -> LeaderboardResponse:
    items = LeaderboardService(db).get_top_runs(limit=10)
    return LeaderboardResponse(items=[LeaderboardEntryResponse(**item) for item in items])
