from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from auth.database import Base
from sqlalchemy.orm import relationship

class Item(Base):
    __tablename__='items'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    category = Column(String, nullable=False)
    quantity = Column(Integer, default=0)
    price = Column(Float, nullable=False)
    date_added = Column(DateTime, default=datetime.utcnow)
    date_restocked = Column(DateTime, default=datetime.utcnow)

    order_items = relationship("OrderItem", back_populates="item")

