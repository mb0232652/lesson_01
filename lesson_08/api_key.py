import os
# читает ключ прям из файла и не создает новые ключи
BASE_URL = "https://ru.yougile.com/api-v2"


def get_api_key():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "api_key.txt")
    with open(path, encoding="utf-8-sig") as f:
        key = f.read().strip()
        print("ключ:", repr(key))
    return key
