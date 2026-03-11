from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import DbSession, require_admin
from app.models.user import User
from app.schemas.submission import SnippetSubmissionResponse, SnippetSubmissionReview
from app.services.submission_service import SubmissionService

router = APIRouter()


@router.get("/snippet-submissions", response_model=list[SnippetSubmissionResponse])
def list_pending_submissions(
    db: DbSession,
    admin_user: Annotated[User, Depends(require_admin)],
) -> list[SnippetSubmissionResponse]:
    submissions = SubmissionService(db).list_pending()
    return [SnippetSubmissionResponse.model_validate(submission) for submission in submissions]


@router.patch("/snippet-submissions/{submission_id}", response_model=SnippetSubmissionResponse)
def review_submission(
    submission_id: int,
    payload: SnippetSubmissionReview,
    db: DbSession,
    admin_user: Annotated[User, Depends(require_admin)],
) -> SnippetSubmissionResponse:
    submission = SubmissionService(db).review_submission(admin_user, submission_id, payload)
    return SnippetSubmissionResponse.model_validate(submission)
