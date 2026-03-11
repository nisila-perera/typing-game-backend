from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.badge import Badge


class BadgeRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def replace_all(self, badges: list[Badge]) -> None:
        self.db.execute(delete(Badge))
        for badge in badges:
            self.db.add(badge)
        self.db.flush()

    def list_all(self) -> list[Badge]:
        return list(self.db.scalars(select(Badge).order_by(Badge.rank_position.asc())))
