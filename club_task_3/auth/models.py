from sqlalchemy import Column, Integer, String, DateTime
from auth.database import Base
from datetime import datetime
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__='users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    date_added = Column(DateTime, default=datetime.utcnow)
    role = Column(String, default='user')                 # 'admin'or 'user'

    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan")

