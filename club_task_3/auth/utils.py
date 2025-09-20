from passlib.context import CryptContext
from datetime import datetime, timedelta
import jwt

SECRTE_KEY="password"
algorithm="HS256"
access_token_expire_minutes=30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")    # Hashing algorithm

def hash_password(pswrd: str):
    return pwd_context.hash(pswrd)
def verify_password(plain_pswrd, hashed_pswrd):
    return pwd_context.verify(plain_pswrd, hashed_pswrd)
def create_access_token(data: dict, expiry_delta: timedelta | None = None):
    to_encode = data.copy()
    if expiry_delta:
        expire = datetime.utcnow() + expiry_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=access_token_expire_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRTE_KEY, algorithm=algorithm)
