import requests
from api_key import get_api_key, BASE_URL


api_key = get_api_key()
headers = {"Authorization": f"Bearer {api_key}"}


# создание проекта для его получения
def test_GET_projects_positive():
    resp = requests.get(BASE_URL + '/projects', headers=headers)
    assert resp.status_code == 200
    assert len(resp.json()["content"]) > 0
    print(resp.json()["content"])


# без заголовка
def test_GET_projects_negative():
    resp = requests.get(BASE_URL + '/projects')
    assert resp.status_code == 401
