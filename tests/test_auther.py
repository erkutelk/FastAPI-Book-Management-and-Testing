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


def test_get_auther_detail(client,create_author,auther_get):
    response=create_author('İsim','Soyisim',True)

    assert response.status_code==200,'Yazar eklenirken hata meydana geldi'

    response_id=response.json()['id']

    assert response.status_code==200


