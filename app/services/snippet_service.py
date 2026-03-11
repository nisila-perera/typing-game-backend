from datetime import UTC, datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.code_snippet import CodeSnippet, SnippetDifficulty
from app.repositories.snippet_repository import SnippetRepository


class SnippetService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.snippet_repository = SnippetRepository(db)

    def list_approved(self, difficulty: SnippetDifficulty | None = None, language: str | None = None) -> list[CodeSnippet]:
        return self.snippet_repository.list_approved(difficulty=difficulty, language=language)

    def get_random_approved(
        self,
        difficulty: SnippetDifficulty | None = None,
        language: str | None = None,
    ) -> CodeSnippet:
        snippet = self.snippet_repository.get_random_approved(difficulty=difficulty, language=language)
        if not snippet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No approved snippet found")
        return snippet

    def get_or_404(self, snippet_id: int) -> CodeSnippet:
        snippet = self.snippet_repository.get_by_id(snippet_id)
        if not snippet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Snippet not found")
        return snippet

    def create_seeded_snippet(
        self,
        title: str,
        language: str,
        difficulty: SnippetDifficulty,
        content: str,
    ) -> CodeSnippet:
        snippet = CodeSnippet(
            title=title,
            language=language,
            difficulty=difficulty,
            content=content,
            approved_at=datetime.now(UTC),
        )
        self.snippet_repository.create(snippet)
        self.db.commit()
        self.db.refresh(snippet)
        return snippet
