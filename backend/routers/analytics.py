from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Order, Rating, Restaurant
from deps import get_db

router = APIRouter(prefix="/analytics", tags=["Analytics"])


# 1️⃣ Average Delivery Time
@router.get("/avg-delivery-time")
def avg_delivery_time(db: Session = Depends(get_db)):
    orders = db.query(Order).filter(Order.delivered_time.isnot(None)).all()

    if not orders:
        return {
            "labels": ["Average"],
            "values": [0]
        }

    total_minutes = 0
    for o in orders:
        diff = o.delivered_time - o.created_at   # ✅ FIXED
        total_minutes += diff.total_seconds() / 60

    avg = round(total_minutes / len(orders), 2)

    return {
        "labels": ["Average"],
        "values": [avg]
    }


# 2️⃣ Peak Orders
@router.get("/peak-orders")
def peak_orders(db: Session = Depends(get_db)):
    result = (
        db.query(
            func.hour(Order.created_at).label("hour"),
            func.count(Order.id).label("count")
        )
        .group_by(func.hour(Order.created_at))
        .order_by(func.hour(Order.created_at))
        .all()
    )

    return {
        "labels": [str(r.hour) for r in result],
        "values": [r.count for r in result]
    }


# 3️⃣ Top Restaurants
@router.get("/top-restaurants")
def top_restaurants(db: Session = Depends(get_db)):
    result = (
        db.query(
            Restaurant.name,
            func.avg(Rating.stars)
        )
        .join(Rating, Restaurant.id == Rating.restaurant_id)
        .group_by(Restaurant.name)
        .order_by(func.avg(Rating.stars).desc())
        .limit(5)
        .all()
    )

    return {
        "labels": [r[0] for r in result],
        "values": [round(r[1], 2) for r in result]
    }
