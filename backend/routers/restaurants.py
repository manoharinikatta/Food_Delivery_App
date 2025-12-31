from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from models import Restaurant
from schemas import RestaurantCreate
from deps import get_db

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])

# ✅ CREATE RESTAURANT
@router.post("/")
def create_restaurant(data: RestaurantCreate, db: Session = Depends(get_db)):
    restaurant = Restaurant(
        name=data.name,
        owner_id=1  # static owner for demo
    )
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant

# ✅ GET ALL RESTAURANTS
@router.get("/")
def list_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()

# ✅ GET RESTAURANT BY ID
@router.get("/{restaurant_id}")
def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()
    if not restaurant:
        return {"detail": "Not Found"}
    return restaurant

# ✅ SEARCH RESTAURANT BY NAME
@router.get("/search")
def search_restaurant(name: str, db: Session = Depends(get_db)):
    return db.query(Restaurant).filter(Restaurant.name == name).all()

@router.delete("/{restaurant_id}")
def delete_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        return {"message": "Restaurant not found"}

    db.delete(restaurant)
    db.commit()

    return {"message": "Restaurant deleted successfully"}
