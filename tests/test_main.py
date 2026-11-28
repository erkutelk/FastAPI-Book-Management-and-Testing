import pytest

def test_homepage(client):
    response = client.get("/book-all")
    assert response.status_code == 200


@pytest.fixture
def create_book(client):
    def _create_book(title:str, description:str, completed:bool,category_id:int=3):
        data={
        "title": title,
        "description": description,
        "category_id": category_id,
        "completed": completed
        }
        response=client.post('/book-add',json=data)
        return response.json()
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

def test_book_delete(client,create_book,delete_book):
    book=create_book('Test','Test-description',True)
    assert book['title']=='Test'
    assert book['description']=='Test-description'
    assert book['completed']==True
    delete_book(book['id'])

def test_book_get(create_book, get_book, delete_book):
    book = create_book('Test', 'Test-description', True)
    get_book_id = book['id']
    response = get_book(get_book_id)

    assert response.status_code == 200
    get_book_data = response.json()

    assert get_book_data['title'] == 'Test'
    assert get_book_data['description'] == 'Test-description'
    assert get_book_data['completed'] == True

    response_delete = delete_book(get_book_id)

    assert response_delete.status_code == 200


def test_book_update(client,create_book,delete_book):
    add_book=create_book('test_1','test_2',True)

    data={
    "title": "title update",
    "description": "description update",
    "completed": True
    }

    book_id=add_book['id']
    response=client.patch(f'/book-update/{book_id}',json=data)
    assert response.status_code==200,'An error occurred while updating the book.'
    delete_book(book_id)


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
            'name':'Güncellenen değer bu şekildedir'
        }
        response=client.patch(f'/category-update/{category_id}',json=data)

        return response

    return _category_update


def test_category_add(category_add):
    Add_category="Name"
    deger=category_add(Add_category)
    response=deger.json()

    assert deger.status_code==200,'Kategori eklenirken hata meydana geldi'
    assert response['name']==Add_category

def test_category_delete(category_add,category_delete):
    book_add=category_add('deger')
    assert book_add.status_code==200

    book_add_id=book_add.json()['id']
    response=category_delete(book_add_id)
    assert response.status_code==200


def test_category_update(category_add,category_delete,category_update):
    book_add=category_add('erwewq')
    assert book_add.status_code==200


    book_add_id=book_add.json()['id']
    category_update_fun=category_update(book_add_id)
    assert category_update_fun.status_code==200

    response=category_delete(book_add_id)
    assert response.status_code==200

def test_category_get_all(category_get):
    response=category_get('/category-all')
    assert response.status_code==200


def test_category_get_id(category_add,category_get,delete_book):
    categori_add=category_add('naberr')
    assert categori_add.status_code==200


    categori_add_id=categori_add.json()['id']
    response=category_get(f'/category/{categori_add_id}')
    assert response.status_code==200

    delete_response=delete_book(categori_add.json()['id'])
    assert delete_response.status_code==200




