from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Badge(Base):
    __tablename__ = "badges"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
    snippet_id: Mapped[int] = mapped_column(ForeignKey("code_snippets.id"), nullable=False, index=True)
    label: Mapped[str] = mapped_column(String(255), nullable=False)
    rank_position: Mapped[int] = mapped_column(nullable=False, index=True)
    awarded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))

    user = relationship("User", back_populates="badges")
    snippet = relationship("CodeSnippet", back_populates="badges")
