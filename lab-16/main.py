"""Лабораторная №16. Получение данных из API и резервные копии."""
from datetime import datetime
from pathlib import Path
import json
import requests
import pandas as pd
BASE=Path(__file__).resolve().parent
DATA=BASE/"data"
URL="https://jsonplaceholder.typicode.com/users"

def get_users():
    response=requests.get(URL,timeout=(4,8))
    print("Задание 1 — HTTP:",response.status_code)
    response.raise_for_status()
    return response.json()

def main():
    try:
        users=get_users()
    except requests.RequestException as exc:
        print("API недоступен:",exc,"Используются учебные данные.")
        users=[
            {"id":1,"name":"Анна Иванова","username":"anna","email":"anna@example.com","phone":"111","website":"anna.test","address":{"city":"Москва"}},
            {"id":2,"name":"Борис Петров","username":"boris","email":"boris@example.com","phone":"222","website":"boris.test","address":{"city":"Казань"}},
            {"id":3,"name":"Вера Сидорова","username":"vera","email":"vera@example.com","phone":"333","website":"vera.test","address":{"city":"Тула"}},
        ]
    print("Задание 2 — пользователей:",len(users))
    for user in users:
        print(user.get("name"),user.get("email"),user.get("address",{}).get("city"))
    df=pd.DataFrame(users)[["id","name","username","email","phone","website"]]
    print("Задание 3 — DataFrame:\n",df.head())
    DATA.mkdir(exist_ok=True)
    df.to_csv(DATA/"users.csv",index=False,encoding="utf-8-sig")
    (DATA/"users.json").write_text(json.dumps(users,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Задание 4 — сохранены CSV и JSON")
    dirty=df.copy(); dirty.loc[0,"email"]=None; dirty=pd.concat([dirty,dirty.iloc[[1]]],ignore_index=True)
    print("Задание 5 — пропуски:\n",dirty.isna().sum(),"\nДубликаты:",dirty.duplicated().sum())
    stamp=datetime.now().strftime("%Y-%m-%d")
    (DATA/f"users_{stamp}.json").write_text(json.dumps(users,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Задание 6 — резервная копия создана")
if __name__=="__main__": main()
