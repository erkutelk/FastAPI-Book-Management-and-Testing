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


def test_category_search(client,category_delete,category_add):
    response_add_category=category_add('TEST')
    assert response_add_category.status_code==200

    response=response_add_category.json()
    search_category=client.get("/category/3/book")
    assert search_category.status_code==200

    delete=category_delete(response['id'])
    assert delete.status_code==200
