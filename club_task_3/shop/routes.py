from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from auth.database import get_db
from inventory.models import Item

router = APIRouter(prefix="/shop", tags=["Shop"])

@router.get("/list")
def list_items(
    db: Session = Depends(get_db),
    category: Optional[str] =None,      # Can be string or None
    min_price: Optional[float] =None,
    max_price: Optional[float] =None,
    search: Optional[str] =None,
):
    query = db.query(Item)
    if category:                                                        # Filter by category if provided
        query = query.filter(Item.category.ilike(f"%{category}%"))
        
    if min_price is not None:                                           # Filter by price range if provided
        query = query.filter(Item.price >= min_price)
    if max_price is not None:
        query = query.filter(Item.price <= max_price)
        
    if search:                                                          # Search by name or description if provided
        query = query.filter((Item.name.ilike(f"%{search}%")) | (Item.description.ilike(f"%{search}%")))
        
    items = query.all()
    return [
    {
        "id": item.id,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "category": item.category,
    }
    for item in items
]
