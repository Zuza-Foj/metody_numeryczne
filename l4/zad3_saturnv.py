import numpy as np
from zad1_tg import brent, newton, bisection, secant
from scipy import optimize

def saturn_v(u, M, m, g, t):
    return u * np.log(M / (M - m*t)) - g*t

def f(t):
    return saturn_v(u, M, m, g, t) - v

def fprim(t):
    return u * m / (M - m * t) - g

if __name__ == '__main__':
    u = 2510
    M = 2.8 * 10**6
    m = 13.3 * 10**3
    g = 9.81
    v = 335

    for t in range(0, 200, 20):
        print(t, f(t))

    a = 20
    b = 180

    x_bis, fx_bis, it_bis, ops_bis = bisection(f, a, b)
    x_sec, fx_sec, it_sec, ops_sec = secant(f, a, b)
    x_new, fx_new, it_new, ops_new = newton(f, fprim, a)
    x_bre, fx_bre, it_bre, ops_bre = brent(f, a, b)

    print(f"bisekcja: t = {x_bis:.8f}, f = {fx_bis: .2e}, iteracje = {it_bis}")
    print(f"sieczne:  t = {x_sec:.8f}, f = {fx_sec: .2e}, iteracje = {it_sec}")
    print(f"Newton:   t = {x_new:.8f}, f = {fx_new: .2e}, iteracje = {it_new}")
    print(f"Brent:    t = {x_bre:.8f}, f = {fx_bre: .2e}, iteracje = {it_bre}")

    print("scipy bisect:", optimize.bisect(f, a, b, xtol=1e-10))
    print("scipy brentq:", optimize.brentq(f, a, b, xtol=1e-10))
    print("scipy sieczne:", optimize.newton(f, a, x1=b, tol=1e-10))
    print("scipy Newton:", optimize.newton(f, a, fprime=fprim, tol=1e-10))