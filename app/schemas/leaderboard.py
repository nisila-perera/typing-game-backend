from datetime import datetime

from pydantic import BaseModel


class LeaderboardEntryResponse(BaseModel):
    rank: int
    user_id: int
    username: str
    snippet_id: int
    snippet_title: str
    net_wpm: float
    accuracy: float
    completed_at: datetime
    badge_label: str


class LeaderboardResponse(BaseModel):
    items: list[LeaderboardEntryResponse]
