"""Лабораторная №19. Линейная регрессия и классификатор kNN."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import mean_absolute_error,accuracy_score
BASE=Path(__file__).resolve().parent
OUT=BASE/"images"; OUT.mkdir(exist_ok=True)
print("Задание 1 — библиотеки импортированы")
rng=np.random.default_rng(42)
hours=np.arange(1,13,dtype=float); scores=40+5*hours+rng.normal(0,4,len(hours))
X=hours.reshape(-1,1)
Xtr,Xte,ytr,yte=train_test_split(X,scores,test_size=.25,random_state=42)
print("Задание 2 — train/test:",len(Xtr),len(Xte))
model=LinearRegression().fit(Xtr,ytr)
print("Задание 3 — coef:",model.coef_[0],"intercept:",model.intercept_)
pred=model.predict(Xte); print("Задание 4 — прогнозы:",np.round(pred,2),"для 6 часов:",model.predict([[6]])[0])
mae=mean_absolute_error(yte,pred); print("Задание 5 — MAE:",round(float(mae),2))
rng=np.random.default_rng(42); n=30
age=rng.integers(14,60,n); minutes=rng.integers(10,400,n)
buy=((age<35)&(minutes>120)).astype(int); flip=rng.choice(n,3,replace=False); buy[flip]=1-buy[flip]
users=pd.DataFrame({"age":age,"minutes":minutes,"bought":buy})
Xu=users[["age","minutes"]]; yu=users["bought"]
X_train,X_test,y_train,y_test=train_test_split(Xu,yu,test_size=.3,random_state=42,stratify=yu)
knn=KNeighborsClassifier(n_neighbors=3).fit(X_train,y_train)
acc=accuracy_score(y_test,knn.predict(X_test))
print("Задание 6 — accuracy:",round(float(acc),2),"новый пользователь:",int(knn.predict(pd.DataFrame([[25,300]],columns=["age","minutes"]))[0]))
plt.figure(figsize=(7,4)); plt.scatter(Xtr[:,0],ytr,label="Train"); plt.scatter(Xte[:,0],yte,color="red",label="Test")
xs=np.linspace(0,12,100); plt.plot(xs,model.intercept_+model.coef_[0]*xs,"g-",label="Regression")
plt.xlabel("Часы подготовки"); plt.ylabel("Оценка"); plt.title("Линейная регрессия"); plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
plt.savefig(OUT/"regression.png",dpi=150); plt.close()
print("Задание 7 — график сохранён.")
