"""create users

Revision ID: b32ba4ba0491
Revises: 4498ed130587
Create Date: 2025-08-31 15:34:33.537544

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b32ba4ba0491'
down_revision: Union[str, Sequence[str], None] = '4498ed130587'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
