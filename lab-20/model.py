"""Лабораторная №20: признаки, обучение и сохранение модели."""
from pathlib import Path
import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
FEATURES=["age","attendance","homework","homework_rate","att_x_hw"]
TARGET="passed"

def build_features(df):
    result=df.copy()
    result["homework_rate"]=result["homework"]/100
    result["att_x_hw"]=result["attendance"]*result["homework_rate"]
    return result

def train_model(df):
    X,y=df[FEATURES],df[TARGET]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
    model=LogisticRegression(max_iter=1000).fit(Xtr,ytr)
    return model,accuracy_score(yte,model.predict(Xte)),Xte,yte

def save_model(model,path="results/model.pkl"):
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("wb") as file: pickle.dump(model,file)

def load_model(path="results/model.pkl"):
    with Path(path).open("rb") as file: return pickle.load(file)
