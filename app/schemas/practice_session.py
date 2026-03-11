from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PracticeSessionStartRequest(BaseModel):
    snippet_id: int


class PracticeSessionCompleteRequest(BaseModel):
    typed_content: str
    elapsed_seconds: float = Field(gt=0)


class PracticeSessionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    snippet_id: int
    started_at: datetime
    completed_at: datetime | None
    elapsed_seconds: float | None
    accuracy: float | None
    gross_wpm: float | None
    net_wpm: float | None
    syntax_per_minute: float | None
    is_completed: bool


class PracticeSessionCompleteResponse(PracticeSessionResponse):
    snippet_title: str
    exact_match: bool
