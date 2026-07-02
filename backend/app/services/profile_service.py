from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.schemas.profile import ProfileCreate, ProfileUpdate


class ProfileService:

    @staticmethod
    def create_profile(
        db: Session,
        profile: ProfileCreate
    ):

        db_profile = Profile(
            **profile.model_dump()
        )

        db.add(db_profile)
        db.commit()
        db.refresh(db_profile)

        return db_profile

    @staticmethod
    def get_profile(
        db: Session,
        user_id: int
    ):

        return (
            db.query(Profile)
            .filter(Profile.user_id == user_id)
            .first()
        )

    @staticmethod
    def update_profile(
        db: Session,
        user_id: int,
        profile: ProfileUpdate
    ):

        db_profile = (
            db.query(Profile)
            .filter(Profile.user_id == user_id)
            .first()
        )

        if not db_profile:
            return None

        update_data = profile.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                db_profile,
                key,
                value
            )

        db.commit()
        db.refresh(db_profile)

        return db_profile

    @staticmethod
    def delete_profile(
        db: Session,
        user_id: int
    ):

        db_profile = (
            db.query(Profile)
            .filter(Profile.user_id == user_id)
            .first()
        )

        if not db_profile:
            return False

        db.delete(db_profile)
        db.commit()

        return True