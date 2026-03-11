from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.code_snippet import CodeSnippet, SnippetDifficulty, SnippetStatus


class SnippetRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_approved(self, difficulty: SnippetDifficulty | None = None, language: str | None = None) -> list[CodeSnippet]:
        query = select(CodeSnippet).where(CodeSnippet.status == SnippetStatus.APPROVED)
        if difficulty:
            query = query.where(CodeSnippet.difficulty == difficulty)
        if language:
            query = query.where(CodeSnippet.language == language)
        query = query.order_by(CodeSnippet.created_at.desc())
        return list(self.db.scalars(query))

    def get_random_approved(
        self,
        difficulty: SnippetDifficulty | None = None,
        language: str | None = None,
    ) -> CodeSnippet | None:
        query = select(CodeSnippet).where(CodeSnippet.status == SnippetStatus.APPROVED)
        if difficulty:
            query = query.where(CodeSnippet.difficulty == difficulty)
        if language:
            query = query.where(CodeSnippet.language == language)
        random_function = func.random()
        if self.db.bind is not None and self.db.bind.dialect.name.startswith("mysql"):
            random_function = func.rand()
        query = query.order_by(random_function).limit(1)
        return self.db.scalar(query)

    def get_by_id(self, snippet_id: int) -> CodeSnippet | None:
        return self.db.get(CodeSnippet, snippet_id)

    def create(self, snippet: CodeSnippet) -> CodeSnippet:
        self.db.add(snippet)
        self.db.flush()
        return snippet
