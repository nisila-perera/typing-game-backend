from sqlalchemy.orm import Session

from app.models.user import User
from app.services.practice_service import PracticeService


class DashboardService:
    def __init__(self, db: Session) -> None:
        self.practice_service = PracticeService(db)

    def get_summary(self, user: User) -> dict[str, object]:
        sessions = self.practice_service.list_user_sessions(user.id, limit=10)
        all_sessions = self.practice_service.list_user_sessions(user.id)

        completed_sessions = [session for session in all_sessions if session.is_completed]
        average_accuracy = round(
            sum((session.accuracy or 0) for session in completed_sessions) / len(completed_sessions),
            2,
        ) if completed_sessions else 0.0
        average_net_wpm = round(
            sum((session.net_wpm or 0) for session in completed_sessions) / len(completed_sessions),
            2,
        ) if completed_sessions else 0.0
        best_net_wpm = round(max((session.net_wpm or 0) for session in completed_sessions), 2) if completed_sessions else 0.0

        return {
            "total_sessions": len(all_sessions),
            "completed_sessions": len(completed_sessions),
            "average_accuracy": average_accuracy,
            "average_net_wpm": average_net_wpm,
            "best_net_wpm": best_net_wpm,
            "recent_sessions": sessions,
        }
