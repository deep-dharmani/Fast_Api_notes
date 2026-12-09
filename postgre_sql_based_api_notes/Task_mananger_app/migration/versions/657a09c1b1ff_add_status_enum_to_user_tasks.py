
"""Add Status enum to user_tasks

Revision ID: 657a09c1b1ff
Revises: ef3a62c56c60
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '657a09c1b1ff'
down_revision: Union[str, Sequence[str], None] = 'ef3a62c56c60'
branch_labels = None
depends_on = None


def upgrade() -> None:

    task_status = sa.Enum(
        "Private",
        "Public",
        name="task_status"
    )

    # First create PostgreSQL ENUM type
    task_status.create(op.get_bind(), checkfirst=True)

    # Then add Status column
    op.add_column(
        'user_tasks',
        sa.Column(
            'Status',
            task_status,
            nullable=False,
            server_default='Private'
        )
    )


def downgrade() -> None:

    # First remove Status column
    op.drop_column('user_tasks', 'Status')

    # Then remove ENUM type
    task_status = sa.Enum(
        "Private",
        "Public",
        name="task_status"
    )

    task_status.drop(op.get_bind(), checkfirst=True)
