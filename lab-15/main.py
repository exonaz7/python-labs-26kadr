"""Лабораторная работа № 15. Графики Matplotlib (задания 1–6)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
IMAGES = BASE / "images"
IMAGES.mkdir(exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"

# Задание 1. Линейный график динамики активности.
days = np.arange(1, 8)
activity = [12, 15, 13, 19, 22, 21, 27]
plt.figure(figsize=(7, 4))
plt.plot(days, activity, marker="o", linewidth=2, label="Задачи за день")
plt.xlabel("День недели")
plt.ylabel("Количество задач")
plt.title("Активность за неделю")
plt.legend(); plt.grid(True, alpha=0.3); plt.tight_layout()
plt.savefig(IMAGES / "plot1.png", dpi=150); plt.close()

# Задание 2. Scatter: зависимость донатов от уровня.
rng = np.random.default_rng(42)
level = rng.integers(1, 100, 60)
donates = level * 15 + rng.normal(0, 200, 60)
plt.figure(figsize=(7, 4))
plt.scatter(level, donates, alpha=0.6)
plt.xlabel("Уровень игрока"); plt.ylabel("Сумма донатов, руб.")
plt.title("Зависимость донатов от уровня"); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.savefig(IMAGES / "scatter_donates.png", dpi=150); plt.close()

# Задание 3. Столбчатая диаграмма игроков по классам.
classes = ["Воин", "Маг", "Стрелок", "Паладин"]
counts = [14, 9, 11, 6]
plt.figure(figsize=(7, 4)); plt.bar(classes, counts)
plt.xlabel("Класс персонажа"); plt.ylabel("Количество игроков")
plt.title("Распределение игроков по классам")
plt.tight_layout(); plt.savefig(IMAGES / "bar_classes.png", dpi=150); plt.close()

# Задание 4. Гистограмма нормального распределения времени задач.
times = rng.normal(loc=120, scale=25, size=500)
plt.figure(figsize=(7, 4)); plt.hist(times, bins=30, edgecolor="black")
plt.xlabel("Время выполнения, мс"); plt.ylabel("Количество задач")
plt.title("Распределение времени выполнения задач")
plt.tight_layout(); plt.savefig(IMAGES / "hist_times.png", dpi=150); plt.close()
print("Задание 4 — среднее:", round(float(times.mean()), 2), "мс; std:", round(float(times.std()), 2))

# Задание 5. Полотно 1×2: слева line, справа scatter.
np.random.seed(42)
x = np.arange(1, 21)
y = x * 3 + np.random.normal(0, 10, 20)
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, y, "o-")
axes[0].set_title("Линейный график")
axes[0].set_xlabel("Время")
axes[0].set_ylabel("Значение")
axes[1].scatter(x, y)
axes[1].set_title("Точечная диаграмма")
axes[1].set_xlabel("Время")
axes[1].set_ylabel("Значение")
fig.tight_layout()
fig.savefig(IMAGES / "subplots.png", dpi=150)
plt.close(fig)

# Задание 6. Финальная проверка: ровно пять обязательных PNG.
required_images = ["plot1.png", "scatter_donates.png", "bar_classes.png",
                   "hist_times.png", "subplots.png"]
for image_name in required_images:
    image_path = IMAGES / image_name
    if not image_path.is_file() or image_path.stat().st_size == 0:
        raise RuntimeError(f"График отсутствует или пуст: {image_name}")
    print("Проверен график:", image_name)
print("Задания 1–6 завершены. В папке images все пять PNG.")
