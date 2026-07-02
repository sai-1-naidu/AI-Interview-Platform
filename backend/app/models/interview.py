from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship

from datetime import datetime

from app.database.base import Base


class InterviewSession(Base):

    __tablename__ = "interview_sessions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    domain_id = Column(
        Integer,
        ForeignKey("domains.id"),
        nullable=False
    )

    difficulty_id = Column(
        Integer,
        ForeignKey("difficulty_levels.id"),
        nullable=False
    )

    duration = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(30),
        default="Not Started"
    )

    score = Column(
        Integer,
        default=0
    )

    started_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    ended_at = Column(
        DateTime,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
    interview_type_id = Column(
        Integer,
        ForeignKey("interview_types.id"),
        nullable=False
    )

    user = relationship(
        "User",
        back_populates="interviews"
    )

    domain = relationship(
        "Domain",
        back_populates="interviews"
    )

    difficulty = relationship(
        "Difficulty",
        back_populates="interviews"
    )

    interview_type = relationship(
        "InterviewType",
        back_populates="interviews"
    )

    questions = relationship(
        "Question",
        back_populates="interview",
        cascade="all, delete"
    )
    coding_submissions = relationship(
        "CodingSubmission",
        back_populates="interview",
        cascade="all, delete"   
    )