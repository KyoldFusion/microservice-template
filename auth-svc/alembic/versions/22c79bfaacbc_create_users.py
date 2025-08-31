"""create users

Revision ID: 22c79bfaacbc
Revises: 69dc430fd468
Create Date: 2025-08-31 15:32:56.856300

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '22c79bfaacbc'
down_revision: Union[str, Sequence[str], None] = '69dc430fd468'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
