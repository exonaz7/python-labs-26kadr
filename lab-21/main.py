import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("robots.csv")
X, y = df.drop(columns="service"), df["service"]
X_tmp, X_test, y_tmp, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(
    X_tmp, y_tmp, test_size=0.25, stratify=y_tmp, random_state=42)
models = {
    "tree": DecisionTreeClassifier(max_depth=3, random_state=42),
    "forest_20": RandomForestClassifier(n_estimators=20, max_depth=3, random_state=42),
    "forest_80": RandomForestClassifier(n_estimators=80, max_depth=6, random_state=42),
}
scores = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    scores[name] = accuracy_score(y_val, model.predict(X_val))
    print(name, round(scores[name], 3))
best = max(scores, key=scores.get)
print("Выбран:", best)
print("Test:", round(accuracy_score(y_test, models[best].predict(X_test)), 3))
importance = pd.Series(models["forest_80"].feature_importances_, index=X.columns)
print(importance.sort_values(ascending=False))
importance.sort_values().plot.barh()
plt.tight_layout()
plt.savefig("importance.png", dpi=140)
