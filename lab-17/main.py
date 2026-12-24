"""Лабораторная №17. Очистка данных для ИИ-моделей."""
from pathlib import Path
import pandas as pd
BASE=Path(__file__).resolve().parent
df=pd.DataFrame({"name":["Анна","Борис","Виктор",None,"Дина","Егор","Анна","Женя"],"age":[22,25,150,30,None,28,22,31],"salary":[50000,None,72000,64000,58000,None,50000,61000],"experience":["2","5","10","3","4","шесть","2","7"]})
print("Задание 1 — исходная таблица:\n",df)
print("Задание 2 — пропуски:\n",df.isna().sum())
clean=df.dropna(subset=["name","age"]).copy()
print("Задание 3 — удалены строки без имени/возраста")
clean["salary"]=clean["salary"].fillna(clean["salary"].mean())
print("Задание 4 — зарплата заполнена средним")
clean=clean.drop_duplicates().copy()
print("Задание 5 — дубликаты удалены")
valid=clean.loc[clean.age<=100,"age"]; clean.loc[clean.age>100,"age"]=valid.median()
print("Задание 6 — выбросы возраста заменены медианой")
clean["experience"]=pd.to_numeric(clean["experience"],errors="coerce")
clean["experience"]=clean["experience"].fillna(clean["experience"].median()).astype(int)
clean["age"]=pd.to_numeric(clean["age"]).astype(int)
clean["salary"]=pd.to_numeric(clean["salary"]).round(2)
print("Задание 7 — типы:",clean.dtypes.to_dict())
out=BASE/"clean_data.csv"; clean.to_csv(out,index=False,encoding="utf-8-sig")
print("Задание 8 — сохранено:",out.name,"\n",clean)
if __name__=="__main__": pass
