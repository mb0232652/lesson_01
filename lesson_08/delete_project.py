import requests
from api_key import get_api_key, BASE_URL


def delete_project(project_id):
    api_key = get_api_key()
    headers = {"Authorization": f"Bearer {api_key}"}
    resp = requests.delete(BASE_URL + f"/projects/{project_id}",
                           headers=headers)
    return resp
