from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Cart
from deps import get_db
from auth import get_current_user   # ✅ correct


router = APIRouter(prefix="/cart", tags=["Cart"])

@router.post("/add")
def add_to_cart(
    menu_id: int,
    quantity: int = 1,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    cart_item = Cart(
        user_id=current_user["user_id"],
        menu_id=menu_id,
        quantity=quantity
    )

    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Item added to cart",
        "cart_id": cart_item.id
    }

@router.get("/")
def get_cart(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return db.query(Cart).filter(
        Cart.user_id == current_user["user_id"]
    ).all()