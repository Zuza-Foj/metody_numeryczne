import numpy as np
from zad1_tg import brent, newton, bisection, secant
from scipy import optimize

R=8.31441
T0=4.44418
G = -1e5

def gibbs(T):
    return -R*T * np.log((T / T0)**2.5)

def f(T):
    return gibbs(T) - G

def fprim(T):
    return -(5 / 2) * R * (np.log(T / T0) + 1)

if __name__ == '__main__':
    a = T0
    b = 10000

    x_bis, fx_bis, it_bis, ops_bis = bisection(f, a, b)
    x_sec, fx_sec, it_sec, ops_sec = secant(f, a, b)
    x_new, fx_new, it_new, ops_new = newton(f, fprim, 1000)
    x_bre, fx_bre, it_bre, ops_bre = brent(f, a, b)

    print(f"bisekcja: T = {x_bis:.8f}, f = {fx_bis: .2e}, iteracje = {it_bis}")
    print(f"sieczne:  T = {x_sec:.8f}, f = {fx_sec: .2e}, iteracje = {it_sec}")
    print(f"Newton:   T = {x_new:.8f}, f = {fx_new: .2e}, iteracje = {it_new}")
    print(f"Brent:    T = {x_bre:.8f}, f = {fx_bre: .2e}, iteracje = {it_bre}")

    print("scipy bisect:", optimize.bisect(f, a, b, xtol=1e-10))
    print("scipy brentq:", optimize.brentq(f, a, b, xtol=1e-10))
    print("scipy sieczne:", optimize.newton(f, a, x1=b, tol=1e-10))
    print("scipy Newton:", optimize.newton(f, a, fprime=fprim, tol=1e-10))



