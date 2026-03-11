from datetime import UTC, datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class SnippetDifficulty(StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class SnippetStatus(StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class SnippetSourceType(StrEnum):
    SEEDED = "seeded"
    USER_SUBMISSION = "user_submission"


class CodeSnippet(Base):
    __tablename__ = "code_snippets"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    language: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    difficulty: Mapped[SnippetDifficulty] = mapped_column(
        Enum(SnippetDifficulty, values_callable=lambda x: [e.value for e in x]),
        nullable=False,
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    source_type: Mapped[SnippetSourceType] = mapped_column(
        Enum(SnippetSourceType, values_callable=lambda x: [e.value for e in x]),
        default=SnippetSourceType.SEEDED,
        nullable=False,
    )
    status: Mapped[SnippetStatus] = mapped_column(
        Enum(SnippetStatus, values_callable=lambda x: [e.value for e in x]),
        default=SnippetStatus.APPROVED,
        nullable=False,
    )
    submitted_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    approved_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )
    approved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    practice_sessions = relationship("PracticeSession", back_populates="snippet")
    badges = relationship("Badge", back_populates="snippet")
