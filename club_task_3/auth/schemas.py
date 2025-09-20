from pydantic import BaseModel

# Authentication Schemas
class UserCreate(BaseModel):
    username: str
    password: str
    role : str="user"               # Default role is user
class UserLogin(BaseModel):
    username: str
    password: str
class TokenResponse(BaseModel):     # Says if the user is logged in or not
    access_token: str
    token_type: str = "bearer"

