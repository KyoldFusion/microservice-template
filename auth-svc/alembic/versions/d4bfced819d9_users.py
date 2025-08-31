"""users

Revision ID: d4bfced819d9
Revises: b32ba4ba0491
Create Date: 2025-08-31 15:48:08.166147

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd4bfced819d9'
down_revision: Union[str, Sequence[str], None] = 'b32ba4ba0491'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
