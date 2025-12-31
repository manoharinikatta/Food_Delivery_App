from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import random

from models import Order
from schemas import OrderCreate
from deps import get_db
from auth import get_current_user   # ✅ correct


router = APIRouter(prefix="/orders", tags=["Orders"])

# ✅ Available delivery partners
DELIVERY_PARTNERS = [
    "Ravi",
    "Suresh",
    "Mahesh",
    "Kiran",
    "Anil"
]

@router.post("/place")
def place_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    # ✅ AUTO ASSIGN DELIVERY PARTNER
    assigned_partner = random.choice(DELIVERY_PARTNERS)

    new_order = Order(
        user_id=current_user["user_id"],
        restaurant_id=order.restaurant_id,
        total_price=order.total_price,
        delivery_partner=assigned_partner,
        estimated_minutes=order.estimated_minutes,
        status="PLACED"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "Order placed successfully",
        "order_id": new_order.id,
        "delivery_partner": assigned_partner
    }

@router.get("/")
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return db.query(Order).filter(
        Order.user_id == current_user["user_id"]
    ).all()

@router.get("/{order_id}")
def get_order_by_id(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user["user_id"]
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order

@router.put("/deliver/{order_id}")
def mark_order_delivered(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    order.status = "DELIVERED"
    order.delivered_time = datetime.utcnow()

    db.commit()
    db.refresh(order)

    return {
        "message": "Order delivered",
        "order_id": order.id,
        "delivered_time": order.delivered_time
    }
