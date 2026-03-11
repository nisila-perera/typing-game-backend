"""Initial schema for MVP backend."""

from typing import Sequence

from alembic import op
import sqlalchemy as sa


revision: str = "20260311_0001"
down_revision: str | None = None
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


user_role_enum = sa.Enum("user", "admin", name="userrole")
snippet_difficulty_enum = sa.Enum("beginner", "intermediate", "advanced", name="snippetdifficulty")
snippet_status_enum = sa.Enum("pending", "approved", "rejected", name="snippetstatus")
snippet_source_enum = sa.Enum("seeded", "user_submission", name="snippetsourcetype")
submission_status_enum = sa.Enum("pending", "approved", "rejected", name="submissionreviewstatus")


def upgrade() -> None:
    bind = op.get_bind()
    if bind.dialect.name.startswith("mysql"):
        enum_types = [
            user_role_enum,
            snippet_difficulty_enum,
            snippet_status_enum,
            snippet_source_enum,
            submission_status_enum,
        ]
        for enum_type in enum_types:
            enum_type.create(bind, checkfirst=True)

    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("username", sa.String(length=100), nullable=False),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("role", user_role_enum, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        mysql_charset="utf8mb4",
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_index("ix_users_id", "users", ["id"], unique=False)
    op.create_index("ix_users_username", "users", ["username"], unique=True)

    op.create_table(
        "code_snippets",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("language", sa.String(length=100), nullable=False),
        sa.Column("difficulty", snippet_difficulty_enum, nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("source_type", snippet_source_enum, nullable=False),
        sa.Column("status", snippet_status_enum, nullable=False),
        sa.Column("submitted_by_user_id", sa.Integer(), nullable=True),
        sa.Column("approved_by_user_id", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["submitted_by_user_id"], ["users.id"]),
        sa.ForeignKeyConstraint(["approved_by_user_id"], ["users.id"]),
        mysql_charset="utf8mb4",
    )
    op.create_index("ix_code_snippets_id", "code_snippets", ["id"], unique=False)
    op.create_index("ix_code_snippets_language", "code_snippets", ["language"], unique=False)
    op.create_index("ix_code_snippets_title", "code_snippets", ["title"], unique=False)

    op.create_table(
        "snippet_submissions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("language", sa.String(length=100), nullable=False),
        sa.Column("proposed_difficulty", snippet_difficulty_enum, nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("review_status", submission_status_enum, nullable=False),
        sa.Column("admin_notes", sa.Text(), nullable=True),
        sa.Column("reviewed_by_user_id", sa.Integer(), nullable=True),
        sa.Column("approved_snippet_id", sa.Integer(), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["approved_snippet_id"], ["code_snippets.id"]),
        sa.ForeignKeyConstraint(["reviewed_by_user_id"], ["users.id"]),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        mysql_charset="utf8mb4",
    )
    op.create_index("ix_snippet_submissions_id", "snippet_submissions", ["id"], unique=False)
    op.create_index("ix_snippet_submissions_language", "snippet_submissions", ["language"], unique=False)
    op.create_index("ix_snippet_submissions_user_id", "snippet_submissions", ["user_id"], unique=False)

    op.create_table(
        "practice_sessions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("snippet_id", sa.Integer(), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("elapsed_seconds", sa.Float(), nullable=True),
        sa.Column("typed_content", sa.Text(), nullable=True),
        sa.Column("accuracy", sa.Float(), nullable=True),
        sa.Column("gross_wpm", sa.Float(), nullable=True),
        sa.Column("net_wpm", sa.Float(), nullable=True),
        sa.Column("syntax_per_minute", sa.Float(), nullable=True),
        sa.Column("is_completed", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(["snippet_id"], ["code_snippets.id"]),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        mysql_charset="utf8mb4",
    )
    op.create_index("ix_practice_sessions_id", "practice_sessions", ["id"], unique=False)
    op.create_index("ix_practice_sessions_snippet_id", "practice_sessions", ["snippet_id"], unique=False)
    op.create_index("ix_practice_sessions_user_id", "practice_sessions", ["user_id"], unique=False)

    op.create_table(
        "badges",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("snippet_id", sa.Integer(), nullable=False),
        sa.Column("label", sa.String(length=255), nullable=False),
        sa.Column("rank_position", sa.Integer(), nullable=False),
        sa.Column("awarded_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["snippet_id"], ["code_snippets.id"]),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        mysql_charset="utf8mb4",
    )
    op.create_index("ix_badges_id", "badges", ["id"], unique=False)
    op.create_index("ix_badges_rank_position", "badges", ["rank_position"], unique=False)
    op.create_index("ix_badges_snippet_id", "badges", ["snippet_id"], unique=False)
    op.create_index("ix_badges_user_id", "badges", ["user_id"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_badges_user_id", table_name="badges")
    op.drop_index("ix_badges_snippet_id", table_name="badges")
    op.drop_index("ix_badges_rank_position", table_name="badges")
    op.drop_index("ix_badges_id", table_name="badges")
    op.drop_table("badges")

    op.drop_index("ix_practice_sessions_user_id", table_name="practice_sessions")
    op.drop_index("ix_practice_sessions_snippet_id", table_name="practice_sessions")
    op.drop_index("ix_practice_sessions_id", table_name="practice_sessions")
    op.drop_table("practice_sessions")

    op.drop_index("ix_snippet_submissions_user_id", table_name="snippet_submissions")
    op.drop_index("ix_snippet_submissions_language", table_name="snippet_submissions")
    op.drop_index("ix_snippet_submissions_id", table_name="snippet_submissions")
    op.drop_table("snippet_submissions")

    op.drop_index("ix_code_snippets_title", table_name="code_snippets")
    op.drop_index("ix_code_snippets_language", table_name="code_snippets")
    op.drop_index("ix_code_snippets_id", table_name="code_snippets")
    op.drop_table("code_snippets")

    op.drop_index("ix_users_username", table_name="users")
    op.drop_index("ix_users_id", table_name="users")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")

    bind = op.get_bind()
    if bind.dialect.name.startswith("mysql"):
        enum_types = [
            submission_status_enum,
            snippet_source_enum,
            snippet_status_enum,
            snippet_difficulty_enum,
            user_role_enum,
        ]
        for enum_type in enum_types:
            enum_type.drop(bind, checkfirst=True)
