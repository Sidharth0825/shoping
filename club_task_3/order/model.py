from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship             # Links tables together
from datetime import datetime
from auth.database import Base

class Order(Base):
    __tablename__ = 'orders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))   
    order_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String(50), default='pending')
    
    user = relationship("User", back_populates="orders")        # When accesed from user, will show all orders
    order_items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = 'order_items'
    
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    item_id = Column(Integer, ForeignKey('items.id'))
    quantity = Column(Integer, default=1)
    
    order = relationship("Order", back_populates="order_items")
    item = relationship("Item", back_populates="order_items")
   