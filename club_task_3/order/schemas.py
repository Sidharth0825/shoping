from typing import List
from pydantic import BaseModel
from datetime import datetime

class OrderItemCreate(BaseModel):
    item_id: int
    quantity: int

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]

class OrderItemResponse(BaseModel):
    item_id: int    
    quantity: int
    class Config:
        from_attributes = True

class OrderResponse(BaseModel):
    id: int
    order_date: datetime
    order_items: List[OrderItemResponse]
    class Config:
        from_attributes = True
