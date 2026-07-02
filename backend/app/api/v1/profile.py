from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.auth.oauth2 import get_current_user

from app.models.user import User

from app.schemas.profile import (
    ProfileCreate,
    ProfileUpdate,
    ProfileResponse
)

from app.services.profile_service import ProfileService


router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


@router.get(
    "/",
    response_model=ProfileResponse
)
def get_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    profile = ProfileService.get_profile(
        db,
        current_user.id
    )

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile


@router.post(
    "/",
    response_model=ProfileResponse
)
def create_profile(
    profile: ProfileCreate,
    db: Session = Depends(get_db)
):

    existing = ProfileService.get_profile(
        db,
        profile.user_id
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Profile already exists"
        )

    return ProfileService.create_profile(
        db,
        profile
    )


@router.put(
    "/",
    response_model=ProfileResponse
)
def update_profile(
    profile: ProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    updated = ProfileService.update_profile(
        db,
        current_user.id,
        profile
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return updated


@router.delete("/")
def delete_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    deleted = ProfileService.delete_profile(
        db,
        current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return {
        "message": "Profile deleted successfully"
    }