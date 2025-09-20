from fastapi import FastAPI
from auth.database import Base, engine
from auth import roles 
from shop import routes as shop_routes
from inventory import inventory
from order import routes as order_routes

Base.metadata.create_all(bind=engine)  # Checks if tables exist that inherit from base, if not creates them
app = FastAPI()
app.include_router(roles.router, prefix="/auth", tags=["Authentication"])
app.include_router(inventory.router, prefix="/inventory", tags=["Inventory"])
app.include_router(shop_routes.router)  # No prefix, uses the one defined in routes.py
app.include_router(order_routes.router, prefix="/order", tags=["Order"])