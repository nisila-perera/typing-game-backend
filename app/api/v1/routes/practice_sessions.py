from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DbSession, get_current_user
from app.models.user import User
from app.schemas.practice_session import (
    PracticeSessionCompleteRequest,
    PracticeSessionCompleteResponse,
    PracticeSessionResponse,
    PracticeSessionStartRequest,
)
from app.services.practice_service import PracticeService
from app.services.snippet_service import SnippetService

router = APIRouter()


@router.post("", response_model=PracticeSessionResponse, status_code=201)
def start_practice_session(
    payload: PracticeSessionStartRequest,
    db: DbSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> PracticeSessionResponse:
    session = PracticeService(db).start_session(current_user, payload.snippet_id)
    return PracticeSessionResponse.model_validate(session)


@router.post("/{session_id}/complete", response_model=PracticeSessionCompleteResponse)
def complete_practice_session(
    session_id: int,
    payload: PracticeSessionCompleteRequest,
    db: DbSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> PracticeSessionCompleteResponse:
    practice_service = PracticeService(db)
    session, exact_match = practice_service.complete_session(
        current_user,
        session_id,
        payload.typed_content,
        payload.elapsed_seconds,
    )
    snippet = SnippetService(db).get_or_404(session.snippet_id)
    return PracticeSessionCompleteResponse(
        **PracticeSessionResponse.model_validate(session).model_dump(),
        snippet_title=snippet.title,
        exact_match=exact_match,
    )
