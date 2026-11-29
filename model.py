from database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

class Author(Base):
    __tablename__="Author"
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    surname = Column(String,nullable=False)
    isActive=Column(Boolean,default=True)
    books = relationship("Todo", back_populates="author")


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(500))
    completed = Column(Boolean, default=False)
    
    category_id=Column(Integer,ForeignKey("categories.id"))
    category = relationship("Category", back_populates="books")
    
    author_id=Column(Integer,ForeignKey("Author.id"))
    author = relationship("Author", back_populates="books")


class Category(Base):
    __tablename__="categories"
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    books = relationship("Todo", back_populates="category")


