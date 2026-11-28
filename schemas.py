
from pydantic import BaseModel, ConfigDict
class TodoCreate(BaseModel):
    title: str
    description: str
    completed: bool = False
    category_id:int |None = None
    # ------ Kullanıcının apiye verileri gönderirken nasıl olması gerektiğini söylüyor

class TodoUpdate(BaseModel):
    title: str | None=None
    description:str | None=None
    completed:bool |None=None
    category_id:int |None = None

class CategoryResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    # category_id: int | None
    category: CategoryResponse | None

    model_config = ConfigDict(from_attributes=True)

class CategoriyAdd(BaseModel):
    name:str

class CategoriyUpdate(BaseModel):
    name:str