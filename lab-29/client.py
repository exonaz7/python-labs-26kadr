from urllib.request import urlopen
from urllib.error import HTTPError
from urllib.parse import quote

BASE = "http://127.0.0.1:8765"
for path in ["/health", "/predict?text=" + quote("Оплата билета"),
             "/predict?text=" + quote("Ошибка игры"),
             "/predict?text=", "/missing"]:
    try:
        with urlopen(BASE + path, timeout=3) as response:
            print(response.status, response.read().decode("utf-8"))
    except HTTPError as error:
        print(error.code, error.read().decode("utf-8"))
