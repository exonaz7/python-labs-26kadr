import json
import os
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("knowledge.json", encoding="utf-8") as file:
    docs = json.load(file)
docs.append({"id": "K7", "text": "Для турнира нужна регистрация за 24 часа."})
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
index = vec.fit_transform([doc["text"] for doc in docs])
print("Документов:", len(docs), "форма:", index.shape)

def retrieve(question, k=2):
    scores = cosine_similarity(vec.transform([question]), index)[0]
    order = scores.argsort()[::-1][:k]
    return [(docs[i], float(scores[i])) for i in order]

def answer(question, threshold=0.15):
    hits = retrieve(question)
    if not hits or hits[0][1] < threshold:
        return "Нет данных в базе знаний"
    doc, score = hits[0]
    return f"[{doc['id']}] {doc['text']} (score={score:.2f})"

questions = ["Как забронировать игровое место?", "Как вернуть билет?",
             "квазипиксель", "Когда нужна регистрация для турнира?"]
for question in questions:
    print(question, "->", answer(question))
print("Проверка порогов:")
for threshold in [0.05, 0.15, 0.40]:
    print("threshold", threshold,
          [answer(q, threshold) for q in questions])
def make_prompt(question):
    hits = retrieve(question)
    if not hits or hits[0][1] < 0.15:
        return None
    context = "\n".join(f"[{doc['id']}] {doc['text']}" for doc, score in hits if score >= 0.15)
    return "Ответь только по контексту, укажи id источника. Если ответа нет, скажи об этом.\nКонтекст:\n" + context + "\nВопрос: " + question

prompt = make_prompt("Как вернуть билет?")
print("Контекст для LLM:", prompt)
if prompt and os.getenv("REAL_LLM") == "1":
    try:
        response = requests.post("http://127.0.0.1:11434/api/chat",
            json={"model": os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b"),
                  "messages": [{"role": "user", "content": prompt}], "stream": False},
            timeout=90)
        response.raise_for_status()
        print(response.json()["message"]["content"])
    except (requests.RequestException, KeyError, ValueError) as error:
        print("Ошибка локальной модели:", type(error).__name__)
