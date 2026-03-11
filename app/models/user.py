from datetime import UTC, datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class UserRole(StrEnum):
    USER = "user"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, values_callable=lambda x: [e.value for e in x]),
        default=UserRole.USER,
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
        onupdate=lambda: datetime.now(UTC),
    )

    practice_sessions = relationship("PracticeSession", back_populates="user")
    snippet_submissions = relationship("SnippetSubmission", back_populates="user", foreign_keys="SnippetSubmission.user_id")
    approved_submissions = relationship("SnippetSubmission", foreign_keys="SnippetSubmission.reviewed_by_user_id")
    created_snippets = relationship("CodeSnippet", foreign_keys="CodeSnippet.submitted_by_user_id")
    approved_snippets = relationship("CodeSnippet", foreign_keys="CodeSnippet.approved_by_user_id")
    badges = relationship("Badge", back_populates="user")
