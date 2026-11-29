from fastapi import FastAPI,Depends
from database import Base, engine
import model
from sqlalchemy.orm import Session
from database import get_db
from schemas import TodoUpdate, TodoCreate, CategoriyAdd, CategoriyUpdate, TodoResponse

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/book/{todo__id}", response_model=TodoResponse,summary='Kitap bilgileri tekli getir',description='kitap bilgilerini tekli bir şekild almak için kullanılır',tags=['Kitap İşlemleri'])
def book_id(todo__id:int,db:Session = Depends(get_db)):
    books=db.query(model.Todo).filter(model.Todo.id==todo__id).first()
    return books


@app.get("/book-all",response_model=list[TodoResponse],summary="Kitapları Listele",description="Veritabanında bulunan tüm kitap kayıtlarını getirir.",tags=["Kitap İşlemleri"])
def get_todos(db:Session = Depends(get_db)):
    todos=db.query(model.Todo).all()
    return todos


@app.post("/book-add",tags=["Kitap İşlemleri"],summary='Kitap ekle',description='Veritabanına yeni bir kitap ekle',response_model=TodoResponse)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):

    new_todo = model.Todo(title=todo.title,
                          description=todo.description,
                          completed=todo.completed,
                          category_id=todo.category_id,
                          author_id=todo.author_id,
                          )

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return new_todo


@app.patch('/book-update/{todo_id}',tags=["Kitap İşlemleri"],description='Veritabanında bulunan kitabı güncelle',summary='Kitabı güncelle')
def book_update(todo_id:int,todo:TodoUpdate,db:Session=Depends(get_db)):
    book=db.query(model.Todo).filter(model.Todo.id==todo_id).first()

    if book is None:
        return {'massage':'kitap bilgisi bulunamadı'}

    if todo.title is not None:
        book.title=todo.title

    if todo.description is not None:
        book.description=todo.description

    if todo.completed is not None:
        book.completed=todo.completed

    if todo.category_id is not None:
        book.category_id=todo.category_id

    if todo.author is not None:
        book.author_id=todo.author_id

    db.commit()
    db.refresh(book)

    return book


@app.delete("/book-delete/{todo_id}",tags=["Kitap İşlemleri"],summary='Kita sil',description='Veritabanında bulunan kitabı sil')
def book_delete(todo_id:int,db:Session=Depends(get_db)):
    book=db.query(model.Todo).filter(model.Todo.id==todo_id).first()

    if book is None:
        return {"message":"Book info not found"}

    db.delete(book)
    db.commit ()
    return {"message":"Book delete successful"}



@app.post('/category-add',tags=["Kitap Kategori İşlemleri"],summary='Kategori Ekle',description='Yeni bir kategori eklemek için kullanılır')
def category_add(category: CategoriyAdd, db: Session = Depends(get_db)):
    new_category=model.Category(name=category.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category

@app.get('/category-all',tags=['Kitap Kategori İşlemleri'],summary='Bütün kategoriler',description='Bütün kategori bilgilerini getirir')
def categori_get(db:Session = Depends(get_db)):
    category_all=db.query(model.Category).all()
    return category_all


@app.get("/category/{id}",tags=['Kitap Kategori İşlemleri'],summary='Kitap kategori detayları',description='Kitap tekli bilgileri getirme')
def category(id:int,db:Session=Depends(get_db)):
    book_get=db.query(model.Category).filter(model.Category.id==id).first()
    return book_get

@app.delete("/category-delete/{id}",tags=['Kitap Kategori İşlemleri'],summary='Kitap kategori sil',description='Kitap kategorisi sil')
def category(id:int,db:Session=Depends(get_db)):
    book_get=db.query(model.Category).filter(model.Category.id==id).first()

    if book_get is None:
        return {'message':'category not found'}
    
    db.delete(book_get)
    db.commit()

    return {"message":"Book Category delete successful"}

@app.patch("/category-update/{category_id}",tags=['Kitap Kategori İşlemleri'],summary="Kitap kategorisi güncelleme",description="Kitap kategorilerini güncellemek için kullanılır")
def category_update(
    category_id: int,
    category: CategoriyUpdate,
    db: Session = Depends(get_db)
):
    book_update = db.query(model.Category).filter(
        model.Category.id == category_id
    ).first()

    if book_update is None:
        return {"message": "Category not found"}

    book_update.name = category.name

    db.commit()
    db.refresh(book_update)

    return book_update

@app.get("/category/{category_id}/book")
def category_book(category_id: int, db: Session = Depends(get_db)):

    category = db.query(model.Category).filter(
        model.Category.id == category_id
    ).first()

    if category is None:
        return {"message": "Category not found"}

    return category.books