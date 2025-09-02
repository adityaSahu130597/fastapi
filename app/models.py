from sqlalchemy import Column, Integer, String, Boolean, DateTime ,ForeignKey
from sqlalchemy.sql import func
from app.database import Base  # Use the Base from database.py
from sqlalchemy.orm import relationship

class Post(Base):
    __tablename__ = "posts"  # table name in SQL Server

    id = Column(Integer, primary_key=True, index=True)
    Singer = Column(String(100), nullable=False)
    Song = Column(String(100), nullable=False)
    Published = Column(Boolean, server_default="1")
    created_at = Column(DateTime, server_default=func.getdate())
    owner_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    
    owner = relationship("User")
  

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String(255), nullable=False, unique=True)  # specify length!
    password = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.getdate())


class Vote(Base):
    __tablename__ = "votes"
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id"), primary_key=True)  # no cascade
