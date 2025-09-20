from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from auth.database import get_db
from . import model, schemas
from inventory.inventory import get_current_user
from auth import models as auth_models

router = APIRouter()

@router.post("/orders/new")
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db), current_user: auth_models.User = Depends(get_current_user)):     
    db_order = model.Order(user_id=current_user.id)
    db.add(db_order)
    db.flush()                  # Saves changes but does not commit, so we can get the id of the order
    
    for item in order.items:
       inv_item = db.query(inventory_models.Item).filter(inventory_models.Item.id == item.item_id).first()
       if not inv_item:
          raise HTTPException(status_code=404, detail=f"Item with id {item.item_id} not found")
       if inv_item.quantity < item.quantity or item.quantity <= 0:
          raise HTTPException(status_code=400, detail=f"Invalid quantity for item id {item.item_id}")
       inv_item.quantity -= item.quantity
       db_item = model.OrderItem(order_id=db_order.id, product_id=item.item_id, quantity=item.quantity)
       db.add(db_item)
       db.commit()
       db.refresh(db_order)
    return {"message": "Order created successfully", "order_id": db_order.id}

@router.get("/orders/{order_id}", response_model=schemas.OrderResponse)
def get_past_order(order_id: int, db: Session = Depends(get_db), current_user: auth_models.User = Depends(get_current_user)):
    db_order = db.query(model.Order).filter(model.Order.user_id == current_user.id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order