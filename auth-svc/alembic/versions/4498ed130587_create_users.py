"""create users

Revision ID: 4498ed130587
Revises: 22c79bfaacbc
Create Date: 2025-08-31 15:34:26.768038

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4498ed130587'
down_revision: Union[str, Sequence[str], None] = '22c79bfaacbc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
