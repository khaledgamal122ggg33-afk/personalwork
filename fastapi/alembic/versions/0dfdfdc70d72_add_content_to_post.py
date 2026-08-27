"""add content to post

Revision ID: 0dfdfdc70d72
Revises: b64bd605b210
Create Date: 2026-08-26 21:11:04.547773

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0dfdfdc70d72'
down_revision: Union[str, Sequence[str], None] = 'b64bd605b210'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column(
        "post",
        sa.Column("content", sa.String(), nullable=True)
    )

def downgrade() -> None:
    op.drop_column("posts",'content')
    pass
