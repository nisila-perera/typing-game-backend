from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.snippet_submission import SnippetSubmission, SubmissionReviewStatus


class SubmissionRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, submission: SnippetSubmission) -> SnippetSubmission:
        self.db.add(submission)
        self.db.flush()
        return submission

    def get_by_id(self, submission_id: int) -> SnippetSubmission | None:
        return self.db.get(SnippetSubmission, submission_id)

    def list_for_user(self, user_id: int) -> list[SnippetSubmission]:
        query = select(SnippetSubmission).where(SnippetSubmission.user_id == user_id).order_by(SnippetSubmission.created_at.desc())
        return list(self.db.scalars(query))

    def list_pending(self) -> list[SnippetSubmission]:
        query = (
            select(SnippetSubmission)
            .where(SnippetSubmission.review_status == SubmissionReviewStatus.PENDING)
            .order_by(SnippetSubmission.created_at.asc())
        )
        return list(self.db.scalars(query))
