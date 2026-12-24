import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

X, digit = load_digits(return_X_y=True)
X = X/16
Xs, Xr, ds, dr = train_test_split(X, digit, test_size=0.4,
                                  stratify=digit, random_state=42)
Xa, Xt, da, dt = train_test_split(Xr, dr, test_size=0.5,
                                  stratify=dr, random_state=42)
ya, yt = da % 2, dt % 2
print("Размеры:", len(Xs), len(Xa), len(Xt))
custom = pd.DataFrame(Xa, columns=[f"p{i}" for i in range(64)])
custom["parity"] = ya
custom.to_csv("custom_parity.csv", index=False)
base = MLPClassifier(hidden_layer_sizes=(32,), max_iter=300,
                     random_state=42, early_stopping=True)
base.fit(Xs, ds)
W, b = base.coefs_[0].copy(), base.intercepts_[0].copy()
def features(data):
    return np.maximum(0, data @ W + b)
print("Форма слоя:", W.shape, b.shape)
baseline = LogisticRegression(max_iter=1000, random_state=42).fit(Xa, ya)
head = LogisticRegression(max_iter=1000, random_state=42).fit(features(Xa), ya)
print("Без переноса:", round(accuracy_score(yt, baseline.predict(Xt)), 3))
print("С переносом:", round(accuracy_score(yt, head.predict(features(Xt))), 3))
np.savez("frozen_weights.npz", W=W, b=b)
joblib.dump(head, "parity_head.joblib")
loaded = np.load("frozen_weights.npz")
assert np.array_equal(W, loaded["W"])
print("Веса сохранены")
