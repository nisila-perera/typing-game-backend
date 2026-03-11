from datetime import UTC, datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.code_snippet import CodeSnippet, SnippetDifficulty, SnippetSourceType, SnippetStatus
from app.models.snippet_submission import SnippetSubmission, SubmissionReviewStatus
from app.models.user import User
from app.repositories.snippet_repository import SnippetRepository
from app.repositories.submission_repository import SubmissionRepository
from app.schemas.submission import SnippetSubmissionCreate, SnippetSubmissionReview


class SubmissionService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.submission_repository = SubmissionRepository(db)
        self.snippet_repository = SnippetRepository(db)

    def create_submission(self, user: User, payload: SnippetSubmissionCreate) -> SnippetSubmission:
        submission = SnippetSubmission(
            user_id=user.id,
            title=payload.title.strip(),
            language=payload.language.strip(),
            proposed_difficulty=payload.proposed_difficulty,
            content=payload.content,
        )
        self.submission_repository.create(submission)
        self.db.commit()
        self.db.refresh(submission)
        return submission

    def list_user_submissions(self, user: User) -> list[SnippetSubmission]:
        return self.submission_repository.list_for_user(user.id)

    def list_pending(self) -> list[SnippetSubmission]:
        return self.submission_repository.list_pending()

    def review_submission(self, admin_user: User, submission_id: int, payload: SnippetSubmissionReview) -> SnippetSubmission:
        submission = self.submission_repository.get_by_id(submission_id)
        if not submission:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Submission not found")
        if submission.review_status != SubmissionReviewStatus.PENDING:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Submission already reviewed")

        submission.review_status = payload.status
        submission.admin_notes = payload.admin_notes
        submission.reviewed_by_user_id = admin_user.id
        submission.reviewed_at = datetime.now(UTC)

        if payload.status == SubmissionReviewStatus.APPROVED:
            difficulty = payload.difficulty or submission.proposed_difficulty
            approved_snippet = CodeSnippet(
                title=submission.title,
                language=submission.language,
                difficulty=SnippetDifficulty(difficulty),
                content=submission.content,
                source_type=SnippetSourceType.USER_SUBMISSION,
                status=SnippetStatus.APPROVED,
                submitted_by_user_id=submission.user_id,
                approved_by_user_id=admin_user.id,
                approved_at=datetime.now(UTC),
            )
            self.snippet_repository.create(approved_snippet)
            self.db.flush()
            submission.approved_snippet_id = approved_snippet.id

        self.db.add(submission)
        self.db.commit()
        self.db.refresh(submission)
        return submission
