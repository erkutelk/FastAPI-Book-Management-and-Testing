import pytest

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


def test_category_get_id(category_add, category_get, category_delete):
    categori_add = category_add('naberr')
    assert categori_add.status_code == 200

    categori_add_id = categori_add.json()['id']

    response = category_get(f'/category/{categori_add_id}')
    assert response.status_code == 200

    assert response.json()['name'] == 'naberr'

    delete_response = category_delete(categori_add_id)
    assert delete_response.status_code == 200