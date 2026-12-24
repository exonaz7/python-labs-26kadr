import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPClassifier

x = np.array([3.0, 2.0])
w = np.array([0.5, -1.0])
b = 0.25
z = x @ w + b
print("z:", z, "ReLU:", max(0, z))

x = np.array([1., 2., 3., 4.])
y = 2*x
weight = 0.0
lr = 0.05
history = []
for _ in range(30):
    error = weight*x-y
    history.append(np.mean(error**2))
    weight -= lr * 2*np.mean(error*x)
print("Вес:", round(weight, 4), "Loss:", history[0], "->", history[-1])
plt.plot(history, marker=".")
plt.xlabel("Epoch")
plt.ylabel("MSE")
plt.tight_layout()
plt.savefig("loss.png", dpi=140)
X = np.array([[0,0],[0,1],[1,0],[1,1]])
target = np.array([0,1,1,0])
net = MLPClassifier(hidden_layer_sizes=(8,), activation="tanh",
                    solver="lbfgs", max_iter=1000, random_state=42)
net.fit(X, target)
print("XOR:", net.predict(X))
print("Слои весов:", [a.shape for a in net.coefs_])
