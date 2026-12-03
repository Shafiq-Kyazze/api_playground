"""create api_request_logs table

Revision ID: 20261017_000001
Revises:
Create Date: 2026-10-17 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "20261017_000001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create the API request log table and the indexes used to look up requests."""
    op.create_table(
        "api_request_logs",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("request_id", sa.String(length=255), nullable=False),
        sa.Column("endpoint", sa.String(length=255), nullable=False),
        sa.Column("http_method", sa.String(length=20), nullable=False),
        sa.Column("input_text", sa.Text(), nullable=False),
        sa.Column("labels", sa.JSON(), nullable=True),
        sa.Column("entities", sa.JSON(), nullable=True),
        sa.Column("cleaned_data", sa.Text(), nullable=True),
        sa.Column("response_payload", sa.JSON(), nullable=True),
        sa.Column("status_code", sa.Integer(), nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=False
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_api_request_logs_id"), "api_request_logs", ["id"], unique=False)
    op.create_index(op.f("ix_api_request_logs_request_id"), "api_request_logs", ["request_id"], unique=False)


def downgrade() -> None:
    """Remove the API request log table and any indexes created for it."""
    op.drop_index(op.f("ix_api_request_logs_request_id"), table_name="api_request_logs")
    op.drop_index(op.f("ix_api_request_logs_id"), table_name="api_request_logs")
    op.drop_table("api_request_logs")
