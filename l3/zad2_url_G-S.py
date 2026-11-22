import numpy as np
from scipy.sparse import csr_matrix
import matplotlib.pyplot as plt

def tridiag_matrix(n):
    data = []
    indices = []
    indptr = []

    for i in range(n):
        indices.extend([(i - 1) % n, i, (i + 1) % n])
        if i == 0:
            data.extend([1, 4, -1])
        elif i == n - 1:
            data.extend([-1, 4, 1])
        else:
            data.extend([-1, 4, -1])
        indptr.append(3 * i)
    indptr.append(3 * n)
    A = csr_matrix((data, indices, indptr), shape=(n, n))
    return A.toarray()


def r_vector(n):
    b = np.zeros(n)
    b[-1] = 100
    return b

def gauss_seidel(A, b, tol=1e-10, iter=1000):
    n = len(b)
    x = np.zeros(n)
    resid = []
    for k in range(iter):
        for i in range(n):
            suma = 0.0
            for j in range(n):
                if j != i:
                    suma += A[i, j] * x[j]
            x[i] = (b[i] - suma) / A[i, i]
        r = np.linalg.norm(A @ x - b)
        resid.append(r)
        if r < tol:
            return x, k + 1, resid
    return x, iter, resid


if __name__ == '__main__':
    print(tridiag_matrix(5))  #test

    n = 20
    A = tridiag_matrix(n)
    b = r_vector(n)

    tol = 1e-10
    x, liczba_iteracji, residua = gauss_seidel(A, b)
    print(liczba_iteracji)
    print(np.linalg.norm(x - np.linalg.solve(A, b)))

    plt.figure(figsize=(9, 5.5), dpi=150)
    iteracje = range(1, len(residua) + 1)

    plt.semilogy(
        iteracje, residua,
        color='#1f77b4', linewidth=2.2,
        marker='o', markersize=5, markerfacecolor='white', markeredgewidth=1.5,
        label=r'Norma residuum $\|Ax^{(k)} - b\|_2$'
    )

    plt.axhline(
        y=tol, color='#d62728', linestyle='--', linewidth=1.3,
        label=f'Próg tolerancji ($tol = {tol:.0e}$)'
    )

    plt.scatter(liczba_iteracji, residua[-1], color='#d62728', zorder=5, s=45)
    plt.annotate(
        f'Stop: k = {liczba_iteracji}\n({residua[-1]:.2e})',
        xy=(liczba_iteracji, residua[-1]),
        xytext=(liczba_iteracji - 5.5, residua[-1] * 25),
        arrowprops=dict(arrowstyle='->', color='#333333', lw=1),
        fontsize=9.5, fontweight='bold', color='#222222',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#f8f9fa', edgecolor='#cccccc')
    )

    plt.title(f'Zbieżność metody Gaussa-Seidla dla układu o rozmiarze $n = {n}$', fontsize=13, fontweight='bold',
              pad=12)
    plt.xlabel('Numer iteracji $k$', fontsize=11)
    plt.ylabel(r'Norma residuum $\|Ax^{(k)} - b\|_2$ (skala logarytmiczna)', fontsize=11)
    plt.xticks(range(0, liczba_iteracji + 2, 2))
    plt.grid(True, which='major', linestyle='-', alpha=0.6)
    plt.grid(True, which='minor', linestyle=':', alpha=0.35)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=10)
    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.show()
