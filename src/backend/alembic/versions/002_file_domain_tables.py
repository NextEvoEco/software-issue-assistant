"""File domain tables.

Revision ID: 002_file_domain_tables
Revises: 001_init_auth_tables
Create Date: 2026-07-30
"""

from __future__ import annotations

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "002_file_domain_tables"
down_revision: Union[str, None] = "001_init_auth_tables"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "uploaded_files",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.String(length=500), nullable=False),
        sa.Column("mime", sa.String(length=255), nullable=False),
        sa.Column("size", sa.Integer(), nullable=False),
        sa.Column("file_type", sa.String(length=16), nullable=False),
        sa.Column("document_type", sa.String(length=64), nullable=True),
        sa.Column("stage", sa.String(length=16), nullable=False, server_default="upload"),
        sa.Column("upload_progress", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("parsed_fields", sa.Text(), nullable=True),
        sa.Column("storage_path", sa.String(length=1024), nullable=False),
        sa.Column("error_message", sa.String(length=1024), nullable=True),
        sa.Column("processing_generation", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("uploaded_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    )
    op.create_index("ix_uploaded_files_owner_id", "uploaded_files", ["owner_id"])
    op.create_index("ix_uploaded_files_file_type", "uploaded_files", ["file_type"])
    op.create_index("ix_uploaded_files_document_type", "uploaded_files", ["document_type"])
    op.create_index("ix_uploaded_files_stage", "uploaded_files", ["stage"])
    op.create_index("ix_uploaded_files_uploaded_at", "uploaded_files", ["uploaded_at"])

    op.create_table(
        "software_issue_segments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("file_id", sa.String(length=36), sa.ForeignKey("uploaded_files.id", ondelete="CASCADE"), nullable=False),
        sa.Column("owner_id", sa.String(length=36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("field_type", sa.String(length=64), nullable=False),
        sa.Column("page", sa.Integer(), nullable=True),
        sa.Column("line", sa.Integer(), nullable=True),
        sa.Column("processing_generation", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False),
    )
    op.create_index("ix_software_issue_segments_file_id", "software_issue_segments", ["file_id"])
    op.create_index("ix_software_issue_segments_owner_id", "software_issue_segments", ["owner_id"])
    op.create_index("ix_software_issue_segments_field_type", "software_issue_segments", ["field_type"])


def downgrade() -> None:
    op.drop_table("software_issue_segments")
    op.drop_table("uploaded_files")
