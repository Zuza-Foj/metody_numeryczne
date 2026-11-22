import numpy as np

m_A = np.array([[1, 1/2, 1/3, 1/4, 1/5],
       [1/2, 1/3, 1/4, 1/5, 1/6],
       [1/3, 1/4, 1/5, 1/6, 1/7],
       [1/4, 1/5, 1/6, 1/7, 1/8],
       [1/5, 1/6, 1/7, 1/8, 1/9]], dtype=np.float64)
b = np.array([5, 4, 3, 2, 1], dtype=np.float64)

m_A32 = m_A.astype(np.float32)
b32 = b.astype(np.float32)
x = np.linalg.solve(m_A32, b32)
r_0 = b - np.matmul(m_A, x)
print("x_0 =", x.tolist())
print("r_0 =", r_0.tolist())

d_l = []
for i in range(1, 8):
    r = b - np.matmul(m_A, x)
    d = np.linalg.solve(m_A32, r)
    x = x + d
    d_l.append(d)
    print(f"iteracja {i}: x = {x.tolist()}")

'''wnioski:
Rowziązania wydają się zbiegać do wektora: x = [-95, 2160, -10710, 17920, -9450],
okazuje się, że małe residuum nie gwarantuje dokładnego wyniku, bo x_0 odbiega od tego,
co wyszło z 8. pętli.'''

