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

x_styczna = np.linspace(4, 11.5, 200)
y_styczna = f2(4.0) + df2(4.0) * (x_styczna - 4.0)

plt.figure(figsize=(9, 5))
plt.plot(x, y, label=r"$f(x) = \cosh(x)\cos(x) - 1$", linewidth=2)
plt.plot(
    x_styczna,
    y_styczna,
    "--",
    color="red",
    label=r"Styczna w $x_0 = 4$ (przecina oś OX w $x_1 \approx 10.66$)",
)

plt.axhline(0, color="black", linewidth=0.8)
plt.axvspan(
    4,
    5,
    color="green",
    alpha=0.15,
    label="Przedział izolacji (4, 5)",
)
plt.scatter([4.0], [f2(4.0)], color="red", zorder=5, label=r"Punkt startowy $x_0 = 4$")

# 2. Zmiana wynik_5 -> wynik_dobry
plt.scatter(
    [wynik_dobry],
    [0],
    color="green",
    zorder=5,
    label=rf"Szukany pierwiastek $\approx {wynik_dobry:.4f}$",
)
plt.scatter(
    [4 - f2(4) / df2(4)],
    [0],
    color="orange",
    zorder=5,
    label=r"$x_1 \approx 10.66$ (poza wykresem [4,8])",
)

plt.xlim(3.8, 11.2)
plt.ylim(-30, 40)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Zachowanie funkcji f(x) i ucieczka stycznej z punktu x0 = 4")
plt.grid(True, linestyle=":")
plt.legend()
plt.tight_layout()
plt.show()

