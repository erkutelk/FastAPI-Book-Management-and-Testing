import pytest

def test_homepage(client):
    response = client.get("/book-all")
    assert response.status_code == 200

def test_book_delete(client,create_book,delete_book):
    book=create_book('Test','Test-description',True)
    book=book.json()
    assert book['title']=='Test'
    assert book['description']=='Test-description'
    assert book['completed']==True
    delete_book(book['id'])

def test_book_get(create_book, get_book, delete_book):
    book = create_book('Test', 'Test-description', True)
    book = book.json()
    get_book_id = book['id']
    response = get_book(get_book_id)

    assert response.status_code == 200
    get_book_data = response.json()

    assert get_book_data['title'] == 'Test'
    assert get_book_data['description'] == 'Test-description'
    assert get_book_data['completed'] == True

    response_delete = delete_book(get_book_id)

    assert response_delete.status_code == 200


def test_book_update(client, create_book, delete_book):
    book = create_book('test_1', 'test_2', True)

    book_id = book.json()['id']

    data = {
        "title": "title update",
        "description": "description update",
        "completed": False
    }

    response = client.patch(f'/book-update/{book_id}', json=data)

    assert response.status_code == 200

    updated_book = response.json()

    assert updated_book['title'] == 'title update'
    assert updated_book['description'] == 'description update'
    assert updated_book['completed'] == False

    delete_book(book_id)

def test_book_delete(client, create_book, delete_book):
    book = create_book('Test', 'Test-description', True)
    book_id=book.json()
    response = delete_book(book_id['id'])

    assert response.status_code == 200

def test_book_category_auther(category_add,create_author,create_book,delete_book,
    auther_delete,
    category_delete):
    response=create_author('naber','Denemee',True)
    assert response.status_code==200

    deger=category_add('Edebiyat')
    assert deger.status_code == 200


    response_auther=response.json()['id']
    response_category=deger.json()['id']
    response_create_book=create_book('İsimsiz Kahraman','Kahraman bir adamın dünyası',True,response_auther,response_category)

    assert response_create_book.status_code == 200

    response_book=response_create_book.json()['id']


    assert delete_book(response_book).status_code==200
    assert category_delete(response_category).status_code==200
    assert auther_delete(response_auther).status_code==200

def test_book_search(client, create_book, category_add, create_author,
                     delete_book, auther_delete, category_delete):

    response = create_author('naber', 'Denemee', True)
    assert response.status_code == 200

    deger = category_add('Edebiyat')
    assert deger.status_code == 200

    response_auther = response.json()['id']
    response_category = deger.json()['id']

    response_create_book = create_book(
        'İsimsiz Kahraman',
        'Kahraman bir adamın dünyası',
        True,
        response_auther,
        response_category
    )

    assert response_create_book.status_code == 200

    book_id = response_create_book.json()['id']

    search_book = client.get(
        '/book-all?search=İsimsiz Kahraman'
    )

    assert search_book.status_code == 200

    books = search_book.json()

    assert len(books) > 0
    assert books[0]['title'] == 'İsimsiz Kahraman'

    assert delete_book(book_id).status_code == 200
    assert category_delete(response_category).status_code == 200
    assert auther_delete(response_auther).status_code == 200



    
