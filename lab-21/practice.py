import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("robots.csv")
X, y = df.drop(columns="service"), df.service
Xtmp, Xtest, ytmp, ytest = train_test_split(X,y,test_size=.2,stratify=y,random_state=42)
Xtr, Xval, ytr, yval = train_test_split(Xtmp,ytmp,test_size=.25,stratify=ytmp,random_state=42)
models = {
    "forest_10": RandomForestClassifier(n_estimators=10,max_depth=2,random_state=42),
    "forest_20": RandomForestClassifier(n_estimators=20,max_depth=3,random_state=42),
    "forest_80": RandomForestClassifier(n_estimators=80,max_depth=6,random_state=42),
    "forest_50_depth2": RandomForestClassifier(n_estimators=50,max_depth=2,random_state=42),
    "forest_50_full": RandomForestClassifier(n_estimators=50,max_depth=None,random_state=42),
}
for name, model in models.items():
    model.fit(Xtr,ytr)
    print(name, "train",round(accuracy_score(ytr,model.predict(Xtr)),3),
          "val",round(accuracy_score(yval,model.predict(Xval)),3))
base=models["forest_80"]
importance=pd.Series(base.feature_importances_,index=X.columns).sort_values()
reduced=X.columns.drop(importance.index[0])
small=RandomForestClassifier(n_estimators=80,max_depth=6,random_state=42).fit(Xtr[reduced],ytr)
print("feature removed:",importance.index[0],"baseline",accuracy_score(yval,base.predict(Xval)),
      "reduced",accuracy_score(yval,small.predict(Xval[reduced])))
