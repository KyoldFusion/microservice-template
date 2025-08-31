"""create users

Revision ID: 69dc430fd468
Revises: 9bbd07bf6829
Create Date: 2025-08-31 15:25:34.706361

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '69dc430fd468'
down_revision: Union[str, Sequence[str], None] = '9bbd07bf6829'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
