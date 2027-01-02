"""Add message attachment columns

Revision ID: c7d4e8a91b25
Revises: 3a2eb914c02f
"""

from alembic import op
import sqlalchemy as sa

revision = 'c7d4e8a91b25'
down_revision = '3a2eb914c02f'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'message',
        sa.Column('file_url', sa.String(length=500), nullable=True)
    )
    op.add_column(
        'message',
        sa.Column('file_name', sa.String(length=255), nullable=True)
    )
    op.add_column(
        'message',
        sa.Column('file_type', sa.String(length=50), nullable=True)
    )
    op.add_column(
        'message',
        sa.Column('file_size', sa.Integer(), nullable=True)
    )


def downgrade():
    op.drop_column('message', 'file_size')
    op.drop_column('message', 'file_type')
    op.drop_column('message', 'file_name')
    op.drop_column('message', 'file_url')
