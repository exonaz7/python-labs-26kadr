"""Лабораторная №15. Визуализация данных Matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE=Path(__file__).resolve().parent
OUT=BASE/"images"; OUT.mkdir(exist_ok=True)
rng=np.random.default_rng(42)
# 1. Линейный график
days=np.arange(1,8); activity=[12,15,13,19,22,21,27]
plt.figure(); plt.plot(days,activity,marker="o"); plt.title("Активность за неделю"); plt.xlabel("День"); plt.ylabel("Задачи"); plt.grid(); plt.savefig(OUT/"plot1.png"); plt.close()
# 2. Точечная диаграмма
level=rng.integers(1,100,60); donate=level*15+rng.normal(0,200,60)
plt.figure(); plt.scatter(level,donate); plt.title("Донаты и уровень"); plt.xlabel("Уровень"); plt.ylabel("Донаты"); plt.savefig(OUT/"scatter_donates.png"); plt.close()
# 3. Столбчатая диаграмма
plt.figure(); plt.bar(["Воин","Маг","Стрелок","Паладин"],[14,9,11,6]); plt.title("Игроки по классам"); plt.savefig(OUT/"bar_classes.png"); plt.close()
# 4. Гистограмма
times=rng.normal(120,25,500)
plt.figure(); plt.hist(times,bins=30); plt.title("Время выполнения"); plt.xlabel("мс"); plt.savefig(OUT/"hist_times.png"); plt.close()
print("Среднее:",round(float(times.mean()),2),"Стандартное отклонение:",round(float(times.std()),2))
# 5. Два графика на одном полотне
x=np.arange(1,21); y=3*x+rng.normal(0,10,20)
fig,ax=plt.subplots(1,2,figsize=(10,4)); ax[0].plot(x,y); ax[0].set_title("Линия"); ax[1].scatter(x,y); ax[1].set_title("Точки"); fig.tight_layout(); fig.savefig(OUT/"subplots.png"); plt.close(fig)
print("Задания 1–5 выполнены. Графики сохранены в images/.")
