from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.badge import Badge
from app.models.code_snippet import CodeSnippet
from app.models.practice_session import PracticeSession
from app.models.user import User
from app.repositories.badge_repository import BadgeRepository


class LeaderboardService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.badge_repository = BadgeRepository(db)

    def get_top_runs(self, limit: int = 10) -> list[dict[str, object]]:
        query = (
            select(PracticeSession, User, CodeSnippet)
            .join(User, PracticeSession.user_id == User.id)
            .join(CodeSnippet, PracticeSession.snippet_id == CodeSnippet.id)
            .where(PracticeSession.is_completed.is_(True))
            .order_by(PracticeSession.net_wpm.desc(), PracticeSession.completed_at.asc())
            .limit(limit)
        )
        rows = self.db.execute(query).all()

        results: list[dict[str, object]] = []
        badges: list[Badge] = []
        for index, row in enumerate(rows, start=1):
            practice_session, user, snippet = row
            badge_label = f"{user.username} - {snippet.title}"
            results.append(
                {
                    "rank": index,
                    "user_id": user.id,
                    "username": user.username,
                    "snippet_id": snippet.id,
                    "snippet_title": snippet.title,
                    "net_wpm": practice_session.net_wpm or 0.0,
                    "accuracy": practice_session.accuracy or 0.0,
                    "completed_at": practice_session.completed_at,
                    "badge_label": badge_label,
                }
            )
            badges.append(
                Badge(
                    user_id=user.id,
                    snippet_id=snippet.id,
                    label=badge_label,
                    rank_position=index,
                )
            )

        self.badge_repository.replace_all(badges)
        self.db.commit()
        return results
