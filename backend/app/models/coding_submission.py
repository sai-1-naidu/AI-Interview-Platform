from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Text,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base


class CodingSubmission(Base):

    __tablename__ = "coding_submissions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    interview_id = Column(
        Integer,
        ForeignKey("interview_sessions.id"),
        nullable=False
    )

    language = Column(String(30))

    question = Column(Text)

    source_code = Column(Text)

    output = Column(Text)

    error = Column(Text)

    runtime = Column(Float)

    memory = Column(Float)

    score = Column(Float)

    ai_feedback = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    interview = relationship(
        "InterviewSession",
        back_populates="coding_submissions"
    )