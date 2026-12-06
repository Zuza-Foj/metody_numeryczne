import math
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize
from zad1_tg import Licznik, newton, bisection

f2 = Licznik(lambda x: np.cosh(x) * np.cos(x) - 1.0, koszt_wywolania=1)
df2 = Licznik(lambda x: np.sinh(x) * np.cos(x) - np.cosh(x) * np.sin(x), koszt_wywolania=1,)

wynik_zly, _, iter_zly, _ = newton(f2, df2, x0=4.0)
print(f"Start z x0 = 4: znaleziono x = {wynik_zly:.10f} (po {iter_zly} iteracjach)")
print("Czy wynik leży w przedziale (4, 5)?", 4 < wynik_zly < 5)

wynik_dobry, _, iter_dobry, _ = bisection(f2, 4.0, 5.0)
print(f"Bisekcja na (4, 5): x = {wynik_dobry:.10f} (po {iter_dobry} iteracjach)")

print("SciPy (x0=4):", optimize.newton(f2, x0=4.0, fprime=df2))

#wykres
x = np.linspace(4, 8, 400)
y = f2(x)

print(f"f(4) = {f2(4.0):.4f}  (znak: {np.sign(f2(4.0)):+.0f})")
print(f"f(5) = {f2(5.0):.4f}  (znak: {np.sign(f2(5.0)):+.0f})")

plt.figure(figsize=(9, 5))
plt.plot(x, y, linewidth=2, label=r"$f(x) = \cosh(x)\cos(x) - 1$")
plt.axhline(0, color="black", linewidth=0.8)
plt.axvspan(4, 5, color="green", alpha=0.15, label="Przedział izolacji (4, 5)")
plt.scatter(
    [4.0, 5.0],
    [f2(4.0), f2(5.0)],
    color="red",
    zorder=5,
    label="Końce przedziału: f(4) < 0, f(5) > 0",
)
plt.scatter(
    [wynik_dobry],
    [0],
    color="green",
    zorder=5,
    label=rf"Pierwiastek $\approx {wynik_dobry:.4f}$",
)
plt.xlim(4, 8)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Funkcja f(x) = cosh(x)cos(x) - 1 w przedziale [4, 8]")
plt.grid(True, linestyle=":")
plt.legend()
plt.tight_layout()

plt.show()

