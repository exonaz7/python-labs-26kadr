import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

df=pd.read_csv("reviews.csv")
Xtr,Xte,ytr,yte=train_test_split(df.text,df.label,test_size=.25,
    stratify=df.label,random_state=42)
examples=["сюжет затянул, понравилось","игра вылетела после обновления",
          "ну да, просто великолепно лагает"]
pipe=make_pipeline(TfidfVectorizer(ngram_range=(1,2)),
    LogisticRegression(max_iter=1000,random_state=42)).fit(Xtr,ytr)
for text,pred in zip(examples,pipe.predict(examples)):
    print(repr(text),"->",pred)
Xa,Xv,ya,yv=train_test_split(Xtr,ytr,test_size=.25,stratify=ytr,random_state=42)
for ngram in [(1,1),(1,2)]:
    model=make_pipeline(TfidfVectorizer(ngram_range=ngram),
        LogisticRegression(max_iter=1000,random_state=42)).fit(Xa,ya)
    print("ngram",ngram,"validation",accuracy_score(yv,model.predict(Xv)),
          "negation",model.predict(["не плохая игра"])[0])
vec=pipe.named_steps["tfidfvectorizer"]
print("unknown nnz:",vec.transform(["квазипиксель"]).nnz,
      "prediction:",pipe.predict(["квазипиксель"])[0])
