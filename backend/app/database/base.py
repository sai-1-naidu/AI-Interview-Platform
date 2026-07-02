from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass


# Import all models so SQLAlchemy registers relationships

from app.models.user import User
from app.models.profile import Profile
from app.models.resume import Resume
from app.models.domain import Domain
from app.models.difficulty import Difficulty
from app.models.interview_type import InterviewType
from app.models.interview import InterviewSession
from app.models.question import Question
from app.models.answer import Answer
from app.models.feedback import Feedback
from app.models.coding_submission import CodingSubmission