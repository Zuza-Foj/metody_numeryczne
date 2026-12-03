from zad2_url_GS import tridiag_matrix, r_vector, gauss_seidel
import numpy as np
import time

def licz_operacje_gs(n, liczba_iteracji):
    return liczba_iteracji * n * n

def licz_operacje_eliminacji(n):
    return n ** 3 / 3 + n ** 2 / 2 # mnożenia + podstawienia w Gaussie

n = 2000
A = tridiag_matrix(n)
b = r_vector(n)

start = time.perf_counter()
x_gs, k, resid = gauss_seidel(A, b, tol=1e-10)
czas_gs = time.perf_counter() - start

start = time.perf_counter()
x_exact = np.linalg.solve(A, b)
czas_exact = time.perf_counter() - start

print("Gauss-Seidel: czas =", czas_gs)
print("Metoda dokładna: czas =", czas_exact)
print("Operacje GS:", licz_operacje_gs(n, k))
print("Operacje eliminacji:", licz_operacje_eliminacji(n))
print("Różnica rozwiązań:", np.linalg.norm(x_gs - x_exact))

