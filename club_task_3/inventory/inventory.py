from fastapi import Depends, HTTPException, APIRouter, Security
from sqlalchemy.orm import Session
from datetime import datetime
from auth.database import get_db
from auth import models as auth_models, utils
from . import models, schemas
from fastapi.security import OAuth2PasswordBearer
import jwt

router = APIRouter(tags=["Inventory"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, utils.SECTRET_KEY, algorithms=[utils.algorithm])
        username = payload.get("sub")
        role = payload.get("role")
        if not username:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        user = db.query(auth_models.User).filter(auth_models.User.username == username).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


def get_current_admin(user: auth_models.User = Security(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins allowed")
    return user


@router.get("/list")
def list_items(
    current_user: auth_models.User = Security(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(models.Item).all()


@router.post("/add")
def add_item(
    item: schemas.CreateItem,
    current_user: auth_models.User = Security(get_current_admin),
    db: Session = Depends(get_db)
):
    try:
        new_item = models.Item(**item.dict(),date_added =datetime.utcnow(), date_restocked =datetime.utcnow())
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return {"msg": "Item added successfully", "item": new_item}
    except Exception as e:
        db.rollback()       # Cancels the transaction if there's an error
        raise HTTPException(status_code=500, detail=f"databse error:{str(e)}")


@router.put("/update")
def update_item(
    item: schemas.UpdateItem,
    current_user: auth_models.User = Security(get_current_admin),
    db: Session = Depends(get_db)
):
    db_item = db.query(models.Item).filter(models.Item.id == item.id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    for key, value in item.dict(exclude_unset=True).items():
        if value is not None and key != "id":
            setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return {"msg": "Item updated successfully", "item": db_item}


@router.put("/restock")
def restock_item(
    item: schemas.RestockItem,
    current_user: auth_models.User = Security(get_current_admin),
    db: Session = Depends(get_db)
):
    db_item = db.query(models.Item).filter(models.Item.id == item.id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db_item.quantity += item.quantity
    db_item.date_restocked = datetime.utcnow()
    db.commit()
    db.refresh(db_item)
    return {"msg": "Item restocked successfully", "item": db_item}


@router.delete("/delete")
def delete_item(
    item_id: int,
    current_user: auth_models.User = Security(get_current_admin),
    db: Session = Depends(get_db)
):
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {"msg": "Item deleted successfully"}
