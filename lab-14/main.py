"""Лабораторная работа № 14. Анализ табличных данных библиотекой Pandas."""
from pathlib import Path
import pandas as pd
BASE = Path(__file__).resolve().parent

# Задание 1. DataFrame «База игроков».
players = {
    "name": ["Vex", "Mira", "Ragnar", "Nyx", "Orion", "Kira", "Dante"],
    "level": [64, 48, 82, 57, 91, 36, 73],
    "klass": ["Воин", "Маг", "Паладин", "Лучник", "Маг", "Шаман", "Воин"],
    "donate": [720, 1350, 2100, 450, 3200, 180, 980],
}
df = pd.DataFrame(players)
print("Задание 1 — первые две строки:\n", df.head(2))

# Задание 2. Создание CSV и чтение обратно.
dataset_path = BASE / "dataset.csv"
df.to_csv(dataset_path, index=False, encoding="utf-8-sig")
df = pd.read_csv(dataset_path, encoding="utf-8-sig")
print("Задание 2 — структура:")
df.info()

# Задание 3. Составной фильтр.
filtered = df[(df["level"] > 50) & (df["klass"].isin(["Маг", "Воин"]))]
print("Задание 3 — фильтрация:\n", filtered)

# Задание 4. Сортировка по донатам.
sorted_df = df.sort_values("donate", ascending=False)
print("Задание 4 — сортировка:\n", sorted_df)

# Задание 5. Расчёт налога.
df["tax"] = (df["donate"] * 0.13).round(2)
print("Задание 5 — налог:\n", df[["name", "donate", "tax"]])

# Задание 6. Средний донат по классу.
class_stats = df.groupby("klass")["donate"].mean().round(2)
print("Задание 6 — средний донат по классам:\n", class_stats)

# Задание 7. Сохранение итоговой таблицы.
result_path = BASE / "players_with_tax.csv"
df.to_csv(result_path, index=False, encoding="utf-8-sig")
print("Задание 7 — сохранено:", result_path.name)
