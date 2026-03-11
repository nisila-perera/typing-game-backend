from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.code_snippet import SnippetDifficulty
from app.models.snippet_submission import SubmissionReviewStatus


class SnippetSubmissionCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    language: str = Field(min_length=2, max_length=100)
    proposed_difficulty: SnippetDifficulty
    content: str = Field(min_length=1)


class SnippetSubmissionReview(BaseModel):
    status: SubmissionReviewStatus
    difficulty: SnippetDifficulty | None = None
    admin_notes: str | None = None


class SnippetSubmissionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    language: str
    proposed_difficulty: SnippetDifficulty
    content: str
    review_status: SubmissionReviewStatus
    admin_notes: str | None
    approved_snippet_id: int | None
    reviewed_at: datetime | None
    created_at: datetime
