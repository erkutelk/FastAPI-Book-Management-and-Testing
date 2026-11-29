import pytest
def test_create_add_author(create_author):
    response=create_author('naber','Denemee',True)
    assert response.status_code==200


def test_get_author_detail(create_author, auther_get):
    created_author = create_author('İsim', 'Soyisim', True)

    assert created_author.status_code == 200

    author_id = created_author.json()['id']

    response = auther_get(author_id)

    assert response.status_code == 200
    assert response.json()['name'] == 'İsim'
    assert response.json()['surname'] == 'Soyisim'




def test_get_author_all(create_author, auther_get_all):
    created_author = create_author('İsim', 'Soyisim', True)

    assert created_author.status_code == 200

    response = auther_get_all()

    assert response.status_code == 200


def test_delete_funcation(create_author, auther_delete):
    created_author = create_author('İsim', 'Soyisim', True)

    assert created_author.status_code == 200

    delete_id = created_author.json()['id']

    response = auther_delete(delete_id)

    assert response.status_code == 200

