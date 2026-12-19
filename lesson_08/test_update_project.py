import requests
from api_key import get_api_key, BASE_URL
from delete_project import delete_project


api_key = get_api_key()
headers = {"Authorization": f"Bearer {api_key}"}


# создание проекта для изменения
def test_update_project_positive():
    project = {"title": "Смена имиджа"}
    resp = requests.post(BASE_URL + '/projects', headers=headers,
                         json=project)
    print(resp.status_code, resp.text)
    project_id = resp.json()["id"]
    resp_put = requests.put(f"{BASE_URL}/projects/{project_id}",
                            headers=headers, json={"title": "ОБНОВЛЕНИЕ"})
    assert resp_put.status_code == 200
    delete_project(project_id)


# создание проекта для выполнения потом негативного
def test_create_project():
    project = {"title": "Смена имиджа-негативный"}
    resp = requests.post(BASE_URL + '/projects', headers=headers, json=project)
    print(resp.status_code, resp.text)
    project_id = resp.json()["id"]
    print(project_id)
    assert resp.status_code == 201


def test_update_project_negative():
    project = {"title": "Смена имиджа-негативный"}
    resp = requests.post(BASE_URL + '/projects', headers=headers, json=project)
    print(resp.status_code, resp.text)
    project_id = resp.json()["id"]
    resp_put = requests.put(f"{BASE_URL}/projects/project_131313",
                            headers=headers,
                            json={"title": "Сменаимиджа-негативный"})
    assert resp_put.status_code == 404
    delete_project(project_id)
