from dataclasses import dataclass
from datetime import UTC, datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.practice_session import PracticeSession
from app.models.user import User
from app.repositories.practice_session_repository import PracticeSessionRepository
from app.services.snippet_service import SnippetService


@dataclass(slots=True)
class PracticeMetrics:
    exact_match: bool
    accuracy: float
    gross_wpm: float
    net_wpm: float
    syntax_per_minute: float


class PracticeService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.practice_session_repository = PracticeSessionRepository(db)
        self.snippet_service = SnippetService(db)

    def start_session(self, user: User, snippet_id: int) -> PracticeSession:
        self.snippet_service.get_or_404(snippet_id)
        practice_session = PracticeSession(user_id=user.id, snippet_id=snippet_id)
        self.practice_session_repository.create(practice_session)
        self.db.commit()
        self.db.refresh(practice_session)
        return practice_session

    def complete_session(self, user: User, session_id: int, typed_content: str, elapsed_seconds: float) -> tuple[PracticeSession, bool]:
        practice_session = self.practice_session_repository.get_by_id(session_id)
        if not practice_session or practice_session.user_id != user.id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Practice session not found")
        if practice_session.is_completed:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Practice session already completed")

        snippet = self.snippet_service.get_or_404(practice_session.snippet_id)
        metrics = self.calculate_metrics(snippet.content, typed_content, elapsed_seconds)

        practice_session.typed_content = typed_content
        practice_session.elapsed_seconds = elapsed_seconds
        practice_session.completed_at = datetime.now(UTC)
        practice_session.accuracy = metrics.accuracy
        practice_session.gross_wpm = metrics.gross_wpm
        practice_session.net_wpm = metrics.net_wpm
        practice_session.syntax_per_minute = metrics.syntax_per_minute
        practice_session.is_completed = metrics.exact_match

        self.db.add(practice_session)
        self.db.commit()
        self.db.refresh(practice_session)
        return practice_session, metrics.exact_match

    def list_user_sessions(self, user_id: int, limit: int | None = None) -> list[PracticeSession]:
        return self.practice_session_repository.list_for_user(user_id=user_id, limit=limit)

    @staticmethod
    def calculate_metrics(expected_content: str, typed_content: str, elapsed_seconds: float) -> PracticeMetrics:
        if elapsed_seconds <= 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Elapsed seconds must be positive")

        total_positions = max(len(expected_content), len(typed_content), 1)
        correct_positions = sum(
            1 for expected_char, typed_char in zip(expected_content, typed_content, strict=False) if expected_char == typed_char
        )
        accuracy = round((correct_positions / total_positions) * 100, 2)
        minutes = elapsed_seconds / 60
        gross_wpm = round((len(typed_content) / 5) / minutes, 2)
        error_penalty = (max(len(typed_content), len(expected_content)) - correct_positions) / 5
        net_wpm = round(max(gross_wpm - (error_penalty / minutes), 0), 2)

        correct_non_whitespace = sum(
            1
            for expected_char, typed_char in zip(expected_content, typed_content, strict=False)
            if expected_char == typed_char and not expected_char.isspace()
        )
        syntax_per_minute = round(correct_non_whitespace / minutes, 2)

        return PracticeMetrics(
            exact_match=typed_content == expected_content,
            accuracy=accuracy,
            gross_wpm=gross_wpm,
            net_wpm=net_wpm,
            syntax_per_minute=syntax_per_minute,
        )
