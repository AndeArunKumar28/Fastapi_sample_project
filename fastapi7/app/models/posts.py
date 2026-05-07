from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from app.database.database import Base
from datetime import datetime

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    quantity = Column(Float, nullable=False)
    rating = Column(Integer, nullable=True)
    good_content = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)