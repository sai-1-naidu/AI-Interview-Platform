import os
import shutil

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.auth.oauth2 import get_current_user

from app.models.user import User

from app.schemas.resume import (
    ResumeCreate,
    ResumeResponse,
    ResumeUpdate
)

from app.services.resume_service import ResumeService

from app.ai.resume_parser import ResumeParser
from app.ai.gemini_service import GeminiService

from app.schemas.resume_analysis import ResumeAnalysisResponse


router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


UPLOAD_FOLDER = "uploads/resumes"


os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@router.post(
    "/upload",
    response_model=ResumeAnalysisResponse
)
def upload_resume(

    file: UploadFile = File(...),

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user)

):

    if not file.filename.endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # Extract text from PDF
    resume_text = ResumeParser.extract_text(file_path)

# Analyze using Gemini
    analysis = GeminiService.analyze_resume(resume_text)

# Get ATS score safely
    ats_score = analysis.get("ats_score", 0)

# Create Resume object
    resume = ResumeCreate(

    user_id=current_user.id,

    file_name=file.filename,

    file_path=file_path,

    file_size=os.path.getsize(file_path),

    ats_score=ats_score

)

    saved_resume = ResumeService.create_resume(
    db,
    resume
)

    return ResumeAnalysisResponse(
        resume=saved_resume,
        analysis=analysis
    )

@router.get(
    "/",
    response_model=ResumeResponse
)
def get_resume(

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user)

):

    resume = ResumeService.get_resume(
        db,
        current_user.id
    )

    if not resume:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return resume


@router.put(
    "/score",
    response_model=ResumeResponse
)
def update_resume_score(

    resume: ResumeUpdate,

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user)

):

    updated = ResumeService.update_resume(

        db,

        current_user.id,

        resume

    )

    if not updated:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return updated


@router.delete("/")
def delete_resume(

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user)

):

    resume = ResumeService.get_resume(
        db,
        current_user.id
    )

    if resume:

        if os.path.exists(resume.file_path):

            os.remove(
                resume.file_path
            )

    deleted = ResumeService.delete_resume(
        db,
        current_user.id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return {

        "message": "Resume deleted successfully"

    }