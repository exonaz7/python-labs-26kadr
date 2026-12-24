"""Лабораторная №20. Полный конвейер обработки данных для ИИ."""
from pathlib import Path
import pandas as pd
from data_utils import generate_data,clean_data
from visual import make_plots
from model import build_features,train_model,save_model,load_model,FEATURES

def main():
    Path("results").mkdir(exist_ok=True)
    print("1. Генерация данных...")
    raw=generate_data(); print("Сырых строк:",len(raw))
    cleaned=clean_data(raw); print("После очистки:",len(cleaned))
    cleaned.to_csv("results/clean_students.csv",index=False)
    print("2. Визуализация...")
    print("График:",make_plots(cleaned))
    print("3. Обучение модели...")
    featured=build_features(cleaned); model,accuracy,_,_=train_model(featured)
    print(f"Accuracy: {accuracy:.2f}")
    for name,value in zip(FEATURES,model.coef_[0]): print(f"{name}: {value:+.3f}")
    print("4. Сохранение и повторная загрузка...")
    save_model(model); restored=load_model()
    sample=pd.DataFrame([[20,90,80,.8,72]],columns=FEATURES)
    prediction=int(restored.predict(sample)[0]); probability=float(restored.predict_proba(sample)[0][1])
    print(f"Новый студент: сдал={prediction}, вероятность={probability:.2f}")
    print("Конвейер завершён.")

if __name__=="__main__": main()
