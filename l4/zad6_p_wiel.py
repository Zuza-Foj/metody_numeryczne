import cmath
import numpy as np
from scipy import linalg

def horner_pochodne(wsp, z):
    n = len(wsp) - 1
    p = wsp[0]
    dp = 0j
    ddp = 0j
    for i in range(1, n + 1):
        ddp = ddp * z + 2.0 * dp
        dp = dp * z + p
        p = p * z + wsp[i]
    return p, dp, ddp

def laguerre_jeden(wsp, z0=0j, tol=1e-12, maxit=100):
    n = len(wsp) - 1
    z = complex(z0)
    for _ in range(maxit):
        p, dp, ddp = horner_pochodne(wsp, z)
        if abs(p) < tol:
            return z

        H = (n - 1) ** 2 * dp**2 - n * (n - 1) * p * ddp
        pierwiastek_H = cmath.sqrt(H)
        m1 = dp + pierwiastek_H
        m2 = dp - pierwiastek_H
        mianownik = m1 if abs(m1) > abs(m2) else m2

        dz = (n * p) / mianownik
        z -= dz
        if abs(dz) < tol:
            return z
    return z

def deflacja(wsp, r):
    nowe_wsp = [wsp[0]]
    for c in wsp[1:-1]:
        nowe_wsp.append(nowe_wsp[-1] * r + c)
    return nowe_wsp

def wszystkie_pierwiastki_laguerre(wsp):
    aktualne_wsp = [complex(c) for c in wsp]
    pierwiastki = []
    while len(aktualne_wsp) > 1:
        r = laguerre_jeden(aktualne_wsp, z0=0j)
        r = laguerre_jeden(wsp, z0=r)
        pierwiastki.append(r)
        aktualne_wsp = deflacja(aktualne_wsp, r)
    return pierwiastki

#w(x) = x^4 + (5+i)x^3 - (8-5i)x^2 + (30-14i)x - 84
wspolczynniki = [1, 5 + 1j, -(8 - 5j), 30 - 14j, -84]
pierwiastki_wlasne = wszystkie_pierwiastki_laguerre(wspolczynniki)

print("Pierwiastki (własna metoda Laguerre'a):")
for i, r in enumerate(pierwiastki_wlasne, start=1):
    re = 0.0 if abs(r.real) < 1e-12 else r.real
    im = 0.0 if abs(r.imag) < 1e-12 else r.imag
    print(f"x_{i} = {complex(re, im)}")

n = len(wspolczynniki) - 1
A = np.zeros((n, n), dtype=complex)
A[0, :] = [-c / wspolczynniki[0] for c in wspolczynniki[1:]]
A[1:, :-1] = np.eye(n - 1)
pierwiastki_scipy = linalg.eigvals(A)
pierwiastki_np = np.roots(wspolczynniki) #np.roots z wykładu, ale zdecydowałam, że dam scipy
print("\nPorównanie z SciPy (wartości własne macierzy towarzyszącej):")
for r in pierwiastki_scipy:
    print(f" {r:.10f}")



