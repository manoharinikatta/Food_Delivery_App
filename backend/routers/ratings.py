# routers/ratings.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Rating
from schemas import RatingCreate
from deps import get_db            # ✅ USE get_db
from auth import get_current_user  # ✅ correct

router = APIRouter(prefix="/ratings", tags=["Ratings"])

@router.post("/")
def add_rating(
    data: RatingCreate,
    db: Session = Depends(get_db),          # ✅ FIXED
    current_user: dict = Depends(get_current_user)
):
    rating = Rating(
        user_id=current_user["user_id"],
        restaurant_id=data.restaurant_id,
        stars=data.stars,
        comment=data.comment
    )

    db.add(rating)
    db.commit()
    db.refresh(rating)

    return {"message": "Rating added successfully"}
