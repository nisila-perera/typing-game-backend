from pydantic import BaseModel

from app.schemas.practice_session import PracticeSessionResponse


class DashboardSummaryResponse(BaseModel):
    total_sessions: int
    completed_sessions: int
    average_accuracy: float
    average_net_wpm: float
    best_net_wpm: float
    recent_sessions: list[PracticeSessionResponse]
