
"""Create missing feature tables

Revision ID: f2c9a71d4b63
Revises: bc7875603e28
"""

from alembic import op
import sqlalchemy as sa

revision = 'f2c9a71d4b63'
down_revision = 'bc7875603e28'
branch_labels = None
depends_on = None


def upgrade():

    # 1. Message reactions
    op.create_table(
        'message_reaction',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('message_id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('emoji', sa.String(length=10), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(
            ['message_id'], ['message.id'],
            name='fk_message_reaction_message_id_message'
        ),
        sa.ForeignKeyConstraint(
            ['user_id'], ['user.id'],
            name='fk_message_reaction_user_id_user'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_message_reaction'),
        sa.UniqueConstraint(
            'message_id', 'user_id',
            name='unique_user_message_reaction'
        )
    )

    # 2. Push subscriptions
    op.create_table(
        'push_subscription',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('endpoint', sa.String(length=500), nullable=False),
        sa.Column('p256dh', sa.String(length=200), nullable=False),
        sa.Column('auth', sa.String(length=200), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(
            ['user_id'], ['user.id'],
            name='fk_push_subscription_user_id_user',
            ondelete='CASCADE'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_push_subscription'),
        sa.UniqueConstraint(
            'endpoint',
            name='uq_push_subscription_endpoint'
        )
    )

    # 3. Lecture sessions
    # IMPORTANT: status is deliberately excluded.
    # Existing migration aeb5d28e2e13 adds that column.
    op.create_table(
        'lecture_session',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('subject_id', sa.Integer(), nullable=False),
        sa.Column('teacher_id', sa.Integer(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('start_time', sa.Time(), nullable=True),
        sa.Column('session_type', sa.String(length=20), nullable=True),
        sa.Column('batch', sa.String(length=10), nullable=True),
        sa.Column('is_extra_lecture', sa.Boolean(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(
            ['subject_id'], ['subject.id'],
            name='fk_lecture_session_subject_id_subject'
        ),
        sa.ForeignKeyConstraint(
            ['teacher_id'], ['user.id'],
            name='fk_lecture_session_teacher_id_user'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_lecture_session')
    )

    op.create_index(
        'ix_lecture_session_date',
        'lecture_session',
        ['date'],
        unique=False
    )

    # 4. Attendance
    op.create_table(
        'attendance',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('session_id', sa.Integer(), nullable=False),
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('is_present', sa.Boolean(), nullable=True),
        sa.Column('remarks', sa.String(length=100), nullable=True),
        sa.ForeignKeyConstraint(
            ['session_id'], ['lecture_session.id'],
            name='fk_attendance_session_id_lecture_session'
        ),
        sa.ForeignKeyConstraint(
            ['student_id'], ['user.id'],
            name='fk_attendance_student_id_user'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_attendance'),
        sa.UniqueConstraint(
            'session_id', 'student_id',
            name='unique_student_session'
        )
    )

    # 5. Holidays
    op.create_table(
        'holiday',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('description', sa.String(length=200), nullable=False),
        sa.Column('branch', sa.String(length=50), nullable=True),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('id', name='pk_holiday')
    )

    op.create_index(
        'ix_holiday_date',
        'holiday',
        ['date'],
        unique=False
    )

    # 6. Attendance summary
    op.create_table(
        'attendance_summary',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('student_id', sa.Integer(), nullable=False),
        sa.Column('theory_attended', sa.Integer(), nullable=True),
        sa.Column('theory_conducted', sa.Integer(), nullable=True),
        sa.Column('theory_percentage', sa.Float(), nullable=True),
        sa.Column('practical_attended', sa.Integer(), nullable=True),
        sa.Column('practical_conducted', sa.Integer(), nullable=True),
        sa.Column('practical_percentage', sa.Float(), nullable=True),
        sa.Column('last_updated', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(
            ['student_id'], ['user.id'],
            name='fk_attendance_summary_student_id_user'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_attendance_summary'),
        sa.UniqueConstraint(
            'student_id',
            name='uq_attendance_summary_student_id'
        )
    )


def downgrade():

    op.drop_table('attendance')
    op.drop_index(
        'ix_lecture_session_date',
        table_name='lecture_session'
    )
    op.drop_table('attendance_summary')
    op.drop_table('holiday')
    op.drop_table('lecture_session')
    op.drop_table('push_subscription')
    op.drop_table('message_reaction')
