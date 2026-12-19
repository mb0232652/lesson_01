import requests
from api_key import get_api_key, BASE_URL
from delete_project import delete_project

api_key = get_api_key()
# проверка ключа по длине
# print("ДЛИНА:", len(api_key))
# print("КОДЫ:", [ord(c) for c in api_key[:5]], [ord(c) for c in api_key[-5:]])
headers = {"Authorization": f"Bearer {api_key}"}


# headers = {"Authorizalion":f"Bearer {get_api_key()}"}
# print(headers)
# позитивный
def test_create_project_positive():
    project = {"title": "Новогодний треш"}
    resp = requests.post(BASE_URL + '/projects',
                         headers=headers, json=project, timeout=30)
    print(resp.status_code, resp.text)
    project_id = resp.json()["id"]
    assert resp.status_code == 201
    delete_project(project_id)


# негативный
def test_create_project_negative():
    project = {"title": ""}
    resp = requests.post(BASE_URL + '/projects',
                         headers=headers, json=project, timeout=30)
    print(resp.status_code, resp.text)
    assert resp.status_code == 400
    assert "error" in resp.json()

# жестко передать ключ прямо в тесте
# import requests

# def test_create_project_positive():
    # headers = {"Authorization":
    # "Bearer
    # 9GKt4crTscNThu-Y6jif3dp5olZIevi7qCwxhiWXVvqBuBHi1pNfx1V1mAbwR8AU"}
    # project = {"title": "Новогодний треш"}
    # resp = requests.post("https://ru.yougile.com/api-v2/projects",
    # headers=headers, json=project, timeout=30)
    # print(resp.status_code, resp.text)
    # assert resp.status_code == 201

# def test_create_project_negative():
    # headers = {"Authorization":
    # "Bearer
    # 9GKt4crTscNThu-Y6jif3dp5olZIevi7qCwxhiWXVvqBuBHi1pNfx1V1mAbwR8AU"}
    # project = {"title": ""}
    # resp = requests.post("https://ru.yougile.com/api-v2/projects",
    # headers=headers, json=project, timeout=30)
    # print(resp.status_code, resp.text)
    # assert resp.status_code == 400
    # assert "error" in resp.json()
