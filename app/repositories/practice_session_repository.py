from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.practice_session import PracticeSession


class PracticeSessionRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, session: PracticeSession) -> PracticeSession:
        self.db.add(session)
        self.db.flush()
        return session

    def get_by_id(self, session_id: int) -> PracticeSession | None:
        return self.db.get(PracticeSession, session_id)

    def list_for_user(self, user_id: int, limit: int | None = None) -> list[PracticeSession]:
        query = select(PracticeSession).where(PracticeSession.user_id == user_id).order_by(PracticeSession.started_at.desc())
        if limit:
            query = query.limit(limit)
        return list(self.db.scalars(query))
