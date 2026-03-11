from fastapi import APIRouter

from app.api.v1.routes import admin, auth, dashboard, leaderboard, practice_sessions, snippet_submissions, snippets

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(snippets.router, prefix="/snippets", tags=["snippets"])
api_router.include_router(practice_sessions.router, prefix="/practice-sessions", tags=["practice-sessions"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(leaderboard.router, prefix="/leaderboard", tags=["leaderboard"])
api_router.include_router(snippet_submissions.router, prefix="/snippet-submissions", tags=["snippet-submissions"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
