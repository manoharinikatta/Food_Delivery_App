from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
import models

from routers import auth_router
from routers import restaurants, orders, ratings, analytics, cart, menu

app = FastAPI(
    title="Food Delivery System",
    description="JWT based Food Delivery Backend",
    version="1.0"
)

# ✅ Create tables when app starts
@app.on_event("startup")
def startup():
    import time
    from sqlalchemy.exc import OperationalError

    for _ in range(10):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Database connected & tables created")
            break
        except OperationalError:
            print("⏳ Waiting for database...")
            time.sleep(2)

# ✅ CORS FIX (VERY IMPORTANT)
# Allows frontend from Docker (8080), Live Server (5500), etc.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # 👈 for demo/exam (safe)
    allow_credentials=True,
    allow_methods=["*"],          # 👈 allows OPTIONS, POST, GET
    allow_headers=["*"],          # 👈 allows Content-Type, Authorization
)

# ✅ Routers
app.include_router(auth_router.router)
app.include_router(restaurants.router)
app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(ratings.router)
app.include_router(analytics.router)

# ✅ Health check
@app.get("/")
def root():
    return {"message": "Food Delivery System API is running"}
