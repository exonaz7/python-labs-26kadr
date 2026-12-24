import sys
import joblib

model = joblib.load("model.joblib")
LABELS = {0: "negative", 1: "positive"}

def classify(text):
    if not isinstance(text, str) or not 1 <= len(text.strip()) <= 200:
        return "Некорректный ввод"
    probabilities = model.predict_proba([text.strip().lower()])[0]
    prediction = int(probabilities.argmax())
    return (LABELS[prediction],
            {LABELS[i]: round(float(probabilities[i]), 3)
             for i in range(len(probabilities))})

if "--interactive" in sys.argv:
    print(classify(input("Сообщение: ")))
else:
    for text in ["отличная игра", "плохая игра", ""]:
        print(repr(text), "->", classify(text))
