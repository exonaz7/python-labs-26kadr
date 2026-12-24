import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

digits=load_digits()
img=digits.images[8]
blur=img.copy()
for row in range(1,7):
    for col in range(1,7):
        blur[row,col]=img[row-1:row+2,col-1:col+2].mean()
fig,axes=plt.subplots(1,2)
for ax,data,title in zip(axes,[img,blur],["Original","Blur"]):
    ax.imshow(data,cmap="gray",vmin=0,vmax=16); ax.set_title(title); ax.axis("off")
fig.savefig("pixels_8.png",dpi=150); plt.close(fig)
Xtr,Xte,ytr,yte=train_test_split(digits.data/16,digits.target,test_size=.25,
    stratify=digits.target,random_state=42)
model=MLPClassifier(hidden_layer_sizes=(32,),max_iter=300,random_state=42,
                    early_stopping=True).fit(Xtr,ytr)
print("real:",digits.target[8],"original prediction:",model.predict((img/16).reshape(1,-1))[0],
      "blur prediction:",model.predict((blur/16).reshape(1,-1))[0])
pred=model.predict(Xte); wrong=np.flatnonzero(pred!=yte)[:4]
fig,axes=plt.subplots(2,2,figsize=(6,6))
for ax in axes.ravel(): ax.axis("off")
for ax,i in zip(axes.ravel(),wrong):
    ax.imshow(Xte[i].reshape(8,8),cmap="gray")
    ax.set_title(f"true {yte[i]} / pred {pred[i]}")
    ax.axis("off")
fig.tight_layout(); fig.savefig("errors.png",dpi=150); plt.close(fig)
