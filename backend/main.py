from fastapi import FastAPI

from app.database.base import Base
from app.database.database import engine

# Import ALL models
from app.models.user import User
from app.models.profile import Profile
from app.models.dashboard import Dashboard
from app.models.resume import Resume

from app.models.domain import Domain
from app.models.difficulty import Difficulty
from app.models.interview_type import InterviewType

from app.models.interview import InterviewSession
from app.models.question import Question
from app.models.answer import Answer
from app.models.feedback import Feedback

# Import routers
from app.api.v1.auth import router as auth_router
from app.api.v1.dashboard import router as dashboard_router
from app.api.v1.profile import router as profile_router
from app.api.v1.resume import router as resume_router
from app.api.v1.interview import router as interview_router
from app.api.v1.question import router as question_router
from app.api.v1.answer import router as answer_router
from app.api.v1.feedback import router as feedback_router
from app.api.v1.voice import router as voice_router
from app.api.v1.coding import router as coding_router
from app.api.v1.live_interview import router as live_interview_router
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.report import router as report_router
from app.api.v1.analytics import router as analytics_router
from app.api.v1.leaderboard import router as leaderboard_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Interview Platform"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory="static"), name="static")


app.include_router(auth_router)
app.include_router(dashboard_router)
app.include_router(profile_router)
app.include_router(resume_router)
app.include_router(interview_router)
app.include_router(question_router)
app.include_router(answer_router)
app.include_router(feedback_router)
app.include_router(voice_router)
app.include_router(coding_router)
app.include_router(live_interview_router)
app.include_router(report_router)
app.include_router(analytics_router)
app.include_router(leaderboard_router)

@app.get("/")
def home():
    return {
        "message": "AI Interview Platform API"
    }