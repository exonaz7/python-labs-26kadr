"""Лабораторная работа № 13. Массивы NumPy и статистика."""
import numpy as np

# Задание 1. Одномерный массив.
numbers = [3, 7, 1, 9, 4]
arr = np.array(numbers)
print("Задание 1:", type(arr), arr.shape, arr.size, arr)

# Задание 2. Векторный перевод температур.
celsius = np.array([0, 10, 20, 30, 40])
fahrenheit = celsius * 9 / 5 + 32
print("Задание 2 — Цельсии:", celsius)
print("Задание 2 — Фаренгейты:", fahrenheit)

# Задание 3. Статистика.
times = np.array([120, 95, 88, 102, 77, 110, 85])
print("Задание 3 — среднее:", np.mean(times))
print("Максимум:", np.max(times), "минимум:", np.min(times))
print("Стандартное отклонение:", np.std(times), "сумма:", np.sum(times))

# Задание 4. Матрица и срезы.
weights = np.array([[0.2, 0.5, 0.8], [0.1, 0.4, 0.9], [0.3, 0.6, 0.7]])
print("Задание 4 — матрица:\n", weights)
print("Форма:", weights.shape)
print("Первая строка:", weights[0, :])
print("Последний столбец:", weights[:, -1])
print("Элемент [1][2]:", weights[1, 2])

# Задание 5. Булева маска.
np.random.seed(42)
values = np.random.randint(1, 101, size=100)
mask = values > 50
print("Задание 5 — маска:", mask)
print("Значения больше 50:", values[mask])

# Задание 6. Средние по столбцам и строкам.
grades = np.array([[5, 4, 3], [4, 4, 5], [3, 5, 5], [4, 3, 4], [5, 5, 4]])
print("Задание 6 — оценки:\n", grades)
print("Среднее по предметам (axis=0):", grades.mean(axis=0))
print("Среднее по студентам (axis=1):", grades.mean(axis=1))
