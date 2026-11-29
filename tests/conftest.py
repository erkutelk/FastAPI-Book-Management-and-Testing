
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Testler için SQLite kullan
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from database import Base, get_db
from main import app
import model


TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


@pytest.fixture
def client():

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


#------------------------BOOK
@pytest.fixture
def create_book(client):
    def _create_book(title:str, description:str, completed:bool,category_id:int=3,author_id:int=4):
        data={
        "title": title,
        "description": description,
        "category_id": category_id,
        "completed": completed,
        "author_id":author_id
        }
        response=client.post('/book-add',json=data)
        return response
    return _create_book

@pytest.fixture
def delete_book(client):
    def _delete_book(book_id:int):
        response=client.delete(f'/book-delete/{book_id}')
        return response

    return _delete_book

@pytest.fixture
def get_book(client):
    def _get_book(get_book_id):
        response=client.get(f'/book/{get_book_id}')

        return response
    return _get_book


#------------------------


#------------------------AUTHER

@pytest.fixture
def create_author(client):
    def _create_author_(name,surname,isActive):
        data={
            'name':name,
            'surname':surname,
            'isActive':isActive
        }
        response=client.post('/author-add',json=data)
        return response

    return _create_author_






@pytest.fixture
def auther_get(client):
    def _category_get_(id):
        response=client.get(f'/author/{id}')

        return response

    return _category_get_


@pytest.fixture
def auther_get_all(client):
    def _auther_all_():
        response=client.get(f'/author-all')

        return response

    return _auther_all_

@pytest.fixture
def auther_delete(client):
    def _auther_delete(id):
        response=client.delete(f'/author/delete/{id}')

        return response

    return _auther_delete
#------------------------


#-------------------------CATEGORY
@pytest.fixture
def category_add(client):
    def _category_add(name):
        data={'name':name}
        response=client.post('/category-add',json=data)

        return response

    return _category_add


@pytest.fixture
def category_get(client):
    def _category_get_(url):
        response=client.get(url)

        return response

    return _category_get_


@pytest.fixture
def category_delete(client):
    def _category_delete(id):
        response=client.delete(f'/category-delete/{id}')

        return response

    return _category_delete


@pytest.fixture
def category_update(client):
    def _category_update(category_id):
        data={
            'name':'update-test'
        }
        response=client.patch(f'/category-update/{category_id}',json=data)

        return response

    return _category_update
