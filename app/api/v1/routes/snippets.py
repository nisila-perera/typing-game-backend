from fastapi import APIRouter, Query

from app.api.deps import DbSession
from app.models.code_snippet import SnippetDifficulty
from app.schemas.snippet import SnippetListResponse, SnippetResponse
from app.services.snippet_service import SnippetService

router = APIRouter()


@router.get("", response_model=SnippetListResponse)
def list_snippets(
    db: DbSession,
    difficulty: SnippetDifficulty | None = None,
    language: str | None = Query(default=None),
) -> SnippetListResponse:
    snippets = SnippetService(db).list_approved(difficulty=difficulty, language=language)
    return SnippetListResponse(items=[SnippetResponse.model_validate(snippet) for snippet in snippets])


@router.get("/random", response_model=SnippetResponse)
def random_snippet(
    db: DbSession,
    difficulty: SnippetDifficulty | None = None,
    language: str | None = Query(default=None),
) -> SnippetResponse:
    snippet = SnippetService(db).get_random_approved(difficulty=difficulty, language=language)
    return SnippetResponse.model_validate(snippet)
