import pytest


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


def test_create_add_author(create_author):
    response=create_author('naber','Denemee',True)
    assert response.status_code==200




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

