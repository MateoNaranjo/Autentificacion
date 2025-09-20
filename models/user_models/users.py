from sqlalchemy import Column, Integer, String
from db import Base

class Users(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    lastname = Column(String(255), nullable=False)
    email=Column(String(255), unique=True, index=True, nullable=False)