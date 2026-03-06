"""add_anonymous_username_to_users

Revision ID: a1aebd078f0b
Revises: ee14f6a255df
Create Date: 2026-02-23 04:30:49.618862

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a1aebd078f0b'
down_revision: Union[str, None] = '995131beb3bc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Add column as nullable first
    op.add_column('users', sa.Column('anonymous_username', sa.String(), nullable=True))
    
    # Generate usernames for existing users using raw SQL
    op.execute("""
        UPDATE users 
        SET anonymous_username = 'User' || FLOOR(RANDOM() * 1000)::TEXT 
        WHERE anonymous_username IS NULL
    """)
    
    # Make the column non-nullable
    op.alter_column('users', 'anonymous_username', nullable=False)


def downgrade() -> None:
    op.drop_column('users', 'anonymous_username')

