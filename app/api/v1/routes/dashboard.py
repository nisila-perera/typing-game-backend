from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DbSession, get_current_user
from app.models.user import User
from app.schemas.dashboard import DashboardSummaryResponse
from app.schemas.practice_session import PracticeSessionResponse
from app.services.dashboard_service import DashboardService

router = APIRouter()


@router.get("/me", response_model=DashboardSummaryResponse)
def my_dashboard(
    db: DbSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> DashboardSummaryResponse:
    summary = DashboardService(db).get_summary(current_user)
    summary["recent_sessions"] = [
        PracticeSessionResponse.model_validate(session) for session in summary["recent_sessions"]
    ]
    return DashboardSummaryResponse(**summary)
