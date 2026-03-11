from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DbSession, get_current_user
from app.models.user import User
from app.schemas.submission import SnippetSubmissionCreate, SnippetSubmissionResponse
from app.services.submission_service import SubmissionService

router = APIRouter()


@router.post("", response_model=SnippetSubmissionResponse, status_code=201)
def create_submission(
    payload: SnippetSubmissionCreate,
    db: DbSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> SnippetSubmissionResponse:
    submission = SubmissionService(db).create_submission(current_user, payload)
    return SnippetSubmissionResponse.model_validate(submission)


@router.get("/me", response_model=list[SnippetSubmissionResponse])
def my_submissions(
    db: DbSession,
    current_user: Annotated[User, Depends(get_current_user)],
) -> list[SnippetSubmissionResponse]:
    submissions = SubmissionService(db).list_user_submissions(current_user)
    return [SnippetSubmissionResponse.model_validate(submission) for submission in submissions]
