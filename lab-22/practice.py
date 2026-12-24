import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPClassifier

x=np.array([3.,2.]); w=np.array([.5,-1.])
print("b=1.0:",x@w+1.0,"ReLU:",max(0,x@w+1.0))
x=np.array([1.,2.,3.,4.]); y=2*x
for lr in [.01,.05,.15]:
    weight=0.; history=[]
    for _ in range(30):
        error=weight*x-y
        history.append(np.mean(error**2))
        weight-=lr*2*np.mean(error*x)
    print("lr",lr,"loss",round(history[0],5),"->",round(history[-1],5))
    plt.plot(history,label=str(lr))
plt.legend(); plt.xlabel("Epoch"); plt.ylabel("MSE")
plt.tight_layout(); plt.savefig("learning_rates.png",dpi=140)
X=np.array([[0,0],[0,1],[1,0],[1,1]]); y=np.array([0,1,1,0])
for size,alpha in [((2,),.0001),((8,),.0001),((8,),.1)]:
    model=MLPClassifier(hidden_layer_sizes=size,activation="tanh",
        solver="lbfgs",max_iter=1000,random_state=42,alpha=alpha).fit(X,y)
    print("XOR",size,"alpha",alpha,model.predict(X),[a.shape for a in model.coefs_])
