from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str

class Login(BaseModel):
    email: str
    password: str

class RestaurantCreate(BaseModel):
    name: str

class MenuCreate(BaseModel):
    name: str
    price: float

class OrderCreate(BaseModel):
    restaurant_id: int
    total_price: float
    estimated_minutes: int



class RatingCreate(BaseModel):
    restaurant_id: int
    stars: int          # 👈 use int (1–5)
    comment: str
    
class CartAdd(BaseModel):
    menu_id: int
    quantity: int = 1
