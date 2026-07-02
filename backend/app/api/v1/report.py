from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.auth.oauth2 import get_current_user

from app.models.user import User
from app.services.report_service import ReportService
from fastapi.responses import StreamingResponse
from app.services.pdf_service import PDFService

router = APIRouter(
    prefix="/report",
    tags=["Report"]
)


@router.get("/{interview_id}")
def get_report(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return ReportService.generate_report(
        db=db,
        interview_id=interview_id
    )
@router.get("/{interview_id}/pdf")
def download_report(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    report = ReportService.generate_report(
        db=db,
        interview_id=interview_id
    )

    pdf = PDFService.generate(report)

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            f"attachment; filename=Nihaa_Report_{interview_id}.pdf"
        }
    )