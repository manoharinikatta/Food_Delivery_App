from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from models import Menu
from schemas import MenuCreate
from deps import get_db

router = APIRouter(
    prefix="/menu",
    tags=["Menu"]
)

@router.post("/{restaurant_id}")
def add_menu_item(
    restaurant_id: int,
    item: MenuCreate,
    db: Session = Depends(get_db)
):
    menu = Menu(
        name=item.name,
        price=item.price,
        restaurant_id=restaurant_id
    )
    db.add(menu)
    db.commit()
    db.refresh(menu)
    return menu

@router.get("/{restaurant_id}")
def get_menu(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Menu).filter(Menu.restaurant_id == restaurant_id).all()

