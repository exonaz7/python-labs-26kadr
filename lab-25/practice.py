import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

X,digit=load_digits(return_X_y=True); X=X/16
Xs,Xr,ds,dr=train_test_split(X,digit,test_size=.4,stratify=digit,random_state=42)
Xa,Xt,da,dt=train_test_split(Xr,dr,test_size=.5,stratify=dr,random_state=42)
ya,yt=da%2,dt%2
base=MLPClassifier(hidden_layer_sizes=(32,),max_iter=300,random_state=42,
                   early_stopping=True).fit(Xs,ds)
W,b=base.coefs_[0].copy(),base.intercepts_[0].copy()
features=lambda data: np.maximum(0,data@W+b)
for count in [len(Xa),100]:
    x,y=Xa[:count],ya[:count]
    raw=LogisticRegression(max_iter=1000,random_state=42).fit(x,y)
    transfer=LogisticRegression(max_iter=1000,random_state=42).fit(features(x),y)
    print("samples",count,"raw",accuracy_score(yt,raw.predict(Xt)),
          "transfer",accuracy_score(yt,transfer.predict(features(Xt))))
scratch=MLPClassifier(hidden_layer_sizes=(32,),max_iter=300,random_state=42,
                      early_stopping=True).fit(Xa,ya)
print("MLP from scratch",accuracy_score(yt,scratch.predict(Xt)))
np.savez("frozen_weights.npz",W=W,b=b)
joblib.dump(transfer,"parity_head.joblib")
loaded=np.load("frozen_weights.npz"); restored=joblib.load("parity_head.joblib")
assert np.array_equal(W,loaded["W"]) and np.array_equal(b,loaded["b"])
assert np.array_equal(transfer.predict(features(Xt[:3])),restored.predict(np.maximum(0,Xt[:3]@loaded["W"]+loaded["b"])))
print("saved predictions match")
