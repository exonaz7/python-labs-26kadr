"""Лабораторная №18. Разметка отзывов и создание признаков."""
from pathlib import Path
import pandas as pd
BASE=Path(__file__).resolve().parent
texts=["Приложение отличное, всё работает быстро!","Удобный интерфейс и понятное меню","После обновления стало намного лучше","Очень доволен, рекомендую всем","Поддержка быстро решила мою проблему","Постоянно зависает и закрывается","Ужасное приложение, ничего не работает","Не могу войти в свой аккаунт","Много ошибок после последнего обновления","Покупка не проходит, деньги списались"]
labels=[1,1,1,1,1,0,0,0,0,0]
df=pd.DataFrame({"text":texts})
print("Задание 1 — отзывы:\n",df)
df["label"]=labels
print("Задание 2 — метки:\n",df[["text","label"]])
df["text_length"]=df["text"].str.len()
print("Задание 3 — длина текста:\n",df[["text","text_length"]])
df["word_count"]=df["text"].str.split().str.len()
print("Задание 4 — число слов:\n",df[["text","word_count"]])
counts=df.label.value_counts().sort_index()
print("Задание 5 — баланс классов:\n",counts)
print("Вывод: классы сбалансированы." if counts.nunique()==1 else "Вывод: классы имеют разный размер.")
result=df[["text_length","word_count","label"]]
result.to_csv(BASE/"labeled_dataset.csv",index=False,encoding="utf-8-sig")
print("Задание 6 — итоговый набор:\n",result)
