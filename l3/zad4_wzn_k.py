import numpy as np
import matplotlib.pyplot as plt

n = 20
diagonala = 0.025 * np.arange(1, n + 1)   # 0.025, 0.05, itd. , 0.5
B = np.diag(diagonala) + np.diag(5 * np.ones(n - 1), k=1)
print(B[:4, :4])

x0 = np.ones(n)
norma_x0 = np.linalg.norm(x0)
x = x0.copy()
eta = []
for k in range(1, 101):
    x = B @ x
    # print(k, x[:3], x[-2:], np.linalg.norm(x))
    eta.append(np.linalg.norm(x) / norma_x0)

plt.semilogy(range(1, 101), eta)
plt.title(r"Zachowanie normy $\eta_k = \|x^{(k)}\|_2 / \|x^{(0)}\|_2$ w kolejnych iteracjach")
plt.xlabel("numer iteracji k")
plt.ylabel(r"$\eta_k = \|x^{(k)}\|_2 / \|x^{(0)}\|_2$")
plt.grid(True)
plt.show()

eta = np.array(eta)
print("max eta:", eta.max(), "dla k =", eta.argmax() + 1)
print("eta_1..eta_5:", eta[:5])
for k in range(1, 101):
    if eta[k - 1] < 1:
        print("najmniejsze k:", k)
        break

