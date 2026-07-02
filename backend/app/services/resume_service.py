from sqlalchemy.orm import Session

from app.models.resume import Resume
from app.schemas.resume import ResumeCreate, ResumeUpdate


class ResumeService:

    @staticmethod
    def create_resume(
        db: Session,
        resume: ResumeCreate
    ):

        existing = (
            db.query(Resume)
            .filter(Resume.user_id == resume.user_id)
            .first()
        )

        if existing:

            existing.file_name = resume.file_name
            existing.file_path = resume.file_path
            existing.file_size = resume.file_size
            existing.ats_score = resume.ats_score

            db.commit()
            db.refresh(existing)

            return existing

        db_resume = Resume(
            **resume.model_dump()
        )

        db.add(db_resume)
        db.commit()
        db.refresh(db_resume)

        return db_resume

    @staticmethod
    def get_resume(
        db: Session,
        user_id: int
    ):

        return (
            db.query(Resume)
            .filter(Resume.user_id == user_id)
            .first()
        )

    @staticmethod
    def update_resume(
        db: Session,
        user_id: int,
        resume: ResumeUpdate
    ):

        db_resume = (
            db.query(Resume)
            .filter(Resume.user_id == user_id)
            .first()
        )

        if not db_resume:
            return None

        update_data = resume.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_resume,
                key,
                value
            )

        db.commit()
        db.refresh(db_resume)

        return db_resume

    @staticmethod
    def delete_resume(
        db: Session,
        user_id: int
    ):

        db_resume = (
            db.query(Resume)
            .filter(Resume.user_id == user_id)
            .first()
        )

        if not db_resume:
            return False

        db.delete(db_resume)
        db.commit()

        return True