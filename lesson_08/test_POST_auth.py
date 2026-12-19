import requests
from credentials import login, password, companyId
base_url = "https://yougile.com/api-v2/auth/keys"


def test_POST_auth():
    creds = {
        'login': login,
        'password': password,
        'companyId': companyId
    }
    # ID взяла из дуфтулс
    print(type(login), type(password), type(companyId))
    resp = requests.post(base_url,  json=creds)
    # вывод ключа в терменале
    print(resp.json())
    assert resp.status_code == 201
