import math
import numpy as np
from scipy import optimize

'''tg(pi - x) = x ---> -tg(x) = x, czyli tg(x) = -x,
Rozwiązaniem trywialnym jest x = 0. Dla 0 < x < pi/2 mamy tg(x) > 0 > -x,
więc nie ma tam pierwiastków. Pierwszy dodatni nietrywialny pierwiastek
leży więc w przedziale (pi/2, pi), gdzie tg(x) < 0.'''

class Licznik:
    def __init__(self, func, koszt_wywolania):
        self.func = func
        self.koszt = koszt_wywolania
        self.ops = 0

    def __call__(self, x):
        self.ops += self.koszt
        return self.func(x)

f = Licznik(lambda x: math.tan(math.pi - x) - x, koszt_wywolania=2)
df = Licznik(lambda x: -1.0 / (math.cos(math.pi - x) ** 2) - 1.0, koszt_wywolania=4)

def bisection(func, x1, x2, tol=1e-10):
    func.ops = 0
    ops = 0
    f1 = func(x1)
    f2 = func(x2)
    if np.sign(f1) == np.sign(f2):
        raise ValueError("Zły przedział izolacji!")
    n = int(math.ceil(math.log(abs(x2 - x1) / tol) / math.log(2.0))) #wykład, strona 28.
    for i in range(1, n + 1):
        x3 = x1 + 0.5 * (x2 - x1)
        ops += 3  # -, *, +
        f3 = func(x3)
        if f3 == 0.0:
            return x3, f3, i, ops + func.ops
        if np.sign(f2) != np.sign(f3):
            x1, f1 = x3, f3
        else:
            x2, f2 = x3, f3
    x3 = x1 + 0.5 * (x2 - x1)
    ops += 3
    fx3 = func(x3)

    return x3, fx3, n, ops + func.ops

def brent(func, a, b, tol=1e-10, maxit=100):
    func.ops = 0
    ops = 0
    fa, fb = func(a), func(b)
    c = 0.5 * (a + b)
    ops += 2
    fc = func(c)
    for k in range(1, maxit + 1):
        num = ( a * fb * fc * (fb - fc)
                + b * fc * fa * (fc - fa)
                + c * fa * fb * (fa - fb) )
        den = (fa - fb) * (fb - fc) * (fc - fa)
        ops += 19
        if den != 0:
            x = -num / den
            ops += 1
        else:
            x = c
        if fa * fc < 0:
            ops += 1
            left, right = a, c
            if left < x < right:
                b, fb = c, fc
                c, fc = x, func(x)
            else:
                b, fb = c, fc
                c = 0.5 * (a + b)
                ops += 2
                fc = func(c)
        else:
            ops += 1
            left, right = c, b
            if left < x < right:
                a, fa = c, fc
                c, fc = x, func(x)
            else:
                a, fa = c, fc
                c = 0.5 * (a + b)
                ops += 2
                fc = func(c)

        if abs(fc) < tol or abs(b - a) < tol:
            ops += 1
            return c, fc, k, ops + func.ops

    return c, fc, maxit, ops + func.ops

def secant(func, a, b, tol=1e-10, maxit=100):
    func.ops = 0
    ops = 0
    x_prev, x_curr = a, b
    f_prev, f_curr = func(x_prev), func(x_curr)
    for k in range(1, maxit + 1):
        dx = f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        x_next = x_curr - dx
        ops += 5
        f_next = func(x_next)
        if abs(f_next) < tol or abs(x_next - x_curr) < tol:
            ops += 1
            return x_next, f_next, k, ops + func.ops
        x_prev, f_prev = x_curr, f_curr
        x_curr, f_curr = x_next, f_next

    return x_curr, f_curr, maxit, ops + func.ops

def newton(func, Df, x0, epsilon=1e-10, maxit=100):
    func.ops = 0
    Df.ops = 0
    ops = 0
    xn = x0
    for n in range(1, maxit + 1):
        fxn = func(xn)
        if abs(fxn) < epsilon:
            return xn, fxn, n - 1, ops + func.ops + Df.ops
        Dfxn = Df(xn)
        if Dfxn == 0:
            return None, None, n, ops + func.ops + Df.ops
        xn = xn - fxn / Dfxn
        ops += 2

    return None, None, maxit, ops + func.ops + Df.ops

if __name__ == "__main__":
    a, b = 1.6, 3.0 #robimy tak, żeby nie trafić w asymptotę
    tol = 1e-10

    res_bis = bisection(f, a, b, tol)
    res_bre = brent(f, a, b, tol)
    res_sec = secant(f, a, b, tol)
    res_new = newton(f, df, 1.6, tol)

    print(
        f"{'Metoda':<12} | {'x':<14} | {'f(x)':<12} | {'Iteracje':<8} |"
        f" {'Mnożenia i dodawania'}"
    )
    print("-" * 72)
    for nazwa, r in [
        ("Bisekcja", res_bis),
        ("M. Brenta", res_bre),
        ("M. siecznych", res_sec),
        ("M. Newtona", res_new),
    ]:
        print(f"{nazwa:<12} | {r[0]:<14.10f} | {r[1]:<12.2e} | {r[2]:<8} | {r[3]}")

    print("\n--- Porównanie ze SciPy ---")
    for nazwa, wynik_scipy in [
        ("SciPy bisect", optimize.bisect(f, a, b, xtol=tol, full_output=True)),
        ("SciPy brentq", optimize.brentq(f, a, b, xtol=tol, full_output=True)),
        ("SciPy secant", optimize.newton(f, x0=a, x1=b, tol=tol, full_output=True)),
        (
                "SciPy newton",
                optimize.newton(f, x0=1.6, fprime=df, tol=tol, full_output=True),
        ),
    ]:
        root, info = wynik_scipy
        print(
            f"{nazwa:<12} | x={root:<14.10f} | iter={info.iterations:<4} |"
            f" wywołania f={info.function_calls}"
        )

