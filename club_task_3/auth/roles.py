from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, utils
from fastapi.security import OAuth2PasswordRequestForm
from .database import get_db

router = APIRouter(tags=["auth"])

@router.post("/user/signup", response_model=schemas.TokenResponse)
def signup_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        if user.role not in ["admin", "user"]:
            raise HTTPException(status_code=400, detail="Role must be 'admin' or 'user'")
        
        existing = db.query(models.User).filter(models.User.username == user.username).first()
        if existing:
            raise HTTPException(status_code=400, detail="Username already taken")
        
        new_user = models.User(
            username=user.username,
            password=utils.hash_password(user.password),
            role=user.role
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        token = utils.create_access_token(data={"sub": new_user.username, "role": new_user.role})
        return {"access_token": token, "token_type": "bearer"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/login", response_model=schemas.TokenResponse)
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not utils.verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    token = utils.create_access_token(data={"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/admin/login", response_model=schemas.TokenResponse)
def login_admin(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user=db.query(models.User).filter(
        models.User.username == user.username, 
        models.User.role == "admin"
        ).first()
    if not db_user or not utils.verify_password(user.password, db_user.password):             # Checks if user exists and password is correct
        raise HTTPException(status_code=401, detail="Invalid credentials or not an admin")
    
    token=utils.create_access_token(data={"sub": db_user.username, "role": db_user.role})
    return {"access_token": token, "token_type": "bearer"}