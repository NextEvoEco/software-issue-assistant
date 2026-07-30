"""Knowledge feedback domain tables.

Revision ID: 003_knowledge_feedback_tables
Revises: 002_file_domain_tables
Create Date: 2026-07-30
"""

from __future__ import annotations

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "003_knowledge_feedback_tables"
down_revision: Union[str, None] = "002_file_domain_tables"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "conversation_answers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("conversation_id", sa.String(length=64), nullable=True),
        sa.Column("query", sa.Text(), nullable=False),
        sa.Column("response_json", sa.Text(), nullable=False),
        sa.Column("response_type", sa.String(length=64), nullable=False),
        sa.Column("low_confidence", sa.Boolean(), nullable=False, server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    )
    op.create_index("ix_conversation_answers_owner_id", "conversation_answers", ["owner_id"])
    op.create_index("ix_conversation_answers_conversation_id", "conversation_answers", ["conversation_id"])

    op.create_table(
        "answer_feedback",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("answer_id", sa.String(length=36), sa.ForeignKey("conversation_answers.id", ondelete="CASCADE"), nullable=False),
        sa.Column("rating", sa.Integer(), nullable=False),
        sa.Column("tags_json", sa.Text(), nullable=False),
        sa.Column("comment", sa.String(length=500), nullable=True),
        sa.Column("assessment_status", sa.String(length=16), nullable=False, server_default="pending"),
        sa.Column("idempotency_key", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.UniqueConstraint("owner_id", "answer_id", name="uq_answer_feedback_owner_answer"),
    )
    op.create_index("ix_answer_feedback_owner_id", "answer_feedback", ["owner_id"])
    op.create_index("ix_answer_feedback_answer_id", "answer_feedback", ["answer_id"])
    op.create_index("ix_answer_feedback_assessment_status", "answer_feedback", ["assessment_status"])
    op.create_index("ix_answer_feedback_idempotency_key", "answer_feedback", ["idempotency_key"], unique=True)

    op.create_table(
        "ai_self_assessments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("feedback_id", sa.String(length=36), sa.ForeignKey("answer_feedback.id", ondelete="CASCADE"), nullable=False),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="pending"),
        sa.Column("overall", sa.Float(), nullable=True),
        sa.Column("relevance", sa.Float(), nullable=True),
        sa.Column("accuracy", sa.Float(), nullable=True),
        sa.Column("completeness", sa.Float(), nullable=True),
        sa.Column("traceability", sa.Float(), nullable=True),
        sa.Column("actionability", sa.Float(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("error_message", sa.String(length=512), nullable=True),
        sa.Column("attempt_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.UniqueConstraint("feedback_id", name="uq_ai_self_assessment_feedback"),
    )
    op.create_index("ix_ai_self_assessments_feedback_id", "ai_self_assessments", ["feedback_id"])
    op.create_index("ix_ai_self_assessments_owner_id", "ai_self_assessments", ["owner_id"])
    op.create_index("ix_ai_self_assessments_status", "ai_self_assessments", ["status"])

    op.create_table(
        "structured_issues",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("public_id", sa.String(length=32), nullable=False),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("answer_id", sa.String(length=36), sa.ForeignKey("conversation_answers.id", ondelete="CASCADE"), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("issue_type", sa.String(length=32), nullable=False),
        sa.Column("severity", sa.String(length=32), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False, server_default="open"),
        sa.Column("source_json", sa.Text(), nullable=False),
        sa.Column("fields_json", sa.Text(), nullable=False),
        sa.Column("evidence_json", sa.Text(), nullable=False),
        sa.Column("query_snapshot", sa.Text(), nullable=False),
        sa.Column("answer_snapshot", sa.Text(), nullable=False),
        sa.Column("idempotency_key", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.UniqueConstraint("owner_id", "idempotency_key", name="uq_structured_issues_owner_idempotency"),
    )
    op.create_index("ix_structured_issues_public_id", "structured_issues", ["public_id"], unique=True)
    op.create_index("ix_structured_issues_owner_id", "structured_issues", ["owner_id"])
    op.create_index("ix_structured_issues_answer_id", "structured_issues", ["answer_id"])


def downgrade() -> None:
    op.drop_table("structured_issues")
    op.drop_table("ai_self_assessments")
    op.drop_table("answer_feedback")
    op.drop_table("conversation_answers")
