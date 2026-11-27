from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from database import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(500))
    completed = Column(Boolean, default=False)
    category_id=Column(Integer,ForeignKey("categories.id"))

class Category(Base):
    __tablename__="categories"
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)