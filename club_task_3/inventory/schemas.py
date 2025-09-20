from pydantic import BaseModel

class CreateItem(BaseModel):
    name: str
    description: str
    price: float
    quantity: int
    category: str
class UpdateItem(BaseModel):
    id:int
    name: str | None = None
    description: str | None = None
    price: float | None = None
    quantity: int | None = None
    category: str | None = None
class RestockItem(BaseModel):
    id: int
    quantity: int