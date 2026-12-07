import numpy as np
from scipy import optimize
from zad1_tg import Licznik, bisection, brent

#funkcja f(x) po podstawieniu y = tan(x) - 1
f5 = Licznik(lambda x: np.cos(x) - 3.0 * np.sin(np.tan(x) - 1.0), koszt_wywolania=1)

#wykład strona 18
def znajdz_przedzialy(func, a, b, dx):
    przedzialy = []
    x1 = a
    f1 = func(x1)
    while x1 < b:
        x2 = min(x1 + dx, b)
        f2 = func(x2)
        if f1 * f2 <= 0:
            przedzialy.append((x1, x2))
        x1, f1 = x2, f2
    return przedzialy

#szukamy wszystkich przedziałów izolacji w (0, 1.5) małym krokiem dx = 0.005
przedzialy = znajdz_przedzialy(f5, 0.0, 1.5, dx=0.005)
print(f"Znaleziono {len(przedzialy)} przedziały izolacji:\n")

def uklad_F(wektor):
    x, y = wektor
    return [np.tan(x) - y - 1.0, np.cos(x) - 3.0 * np.sin(y)]

print(f"{'Nr':<3} | {'Przedział x':<17} | {'x (własne)':<14} | {'y = tg(x)-1':<14} |"
      f" {'x (SciPy fsolve)': <14} | {'y (SciPy fsolve)'}")
print("-" * 88)

for i, (a, b) in enumerate(przedzialy, start=1):
    x_sol, _, _, _ = bisection(f5, a, b, tol=1e-12)
    y_sol = np.tan(x_sol) - 1.0

    x_scipy, y_scipy = optimize.fsolve(uklad_F, x0=[x_sol, y_sol])

    print(f"{i:<3} | ({a:.3f}, {b:.3f})    | {x_sol:<14.10f} |"
          f" {y_sol:<14.10f} | {x_scipy:14.10f} | {y_scipy:.10f}")



