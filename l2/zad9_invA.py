import numpy as np
from gauss_jordan import gauss_jordan

mA = np.array([[1, 3, -9, 6, 4], [2, -1, 6, 7, 1], [3, 2, -3, 15, 5], [8, -1, 1, 4, 2], [11, 1, -2, 18, 7]])
det_mA = np.linalg.det(mA)
print('det(A):', det_mA)

n = mA.shape[0]
I = np.eye(n)
A_inv_w = np.zeros((n, n))

try:
    for j in range(n):
        A_inv_w[:, j] = gauss_jordan(mA, I[:, j])
    print("Macierz odwrotna (własna):\n", A_inv_w)
except ValueError as e:
    print("Własna funkcja zatrzymała się:", e)

'''Własna funkcja zwraca wartości rzędu 10^15, ponieważ w trakcie eliminacji Gaussa wskutek błędów zaokrągleń 
na przekątnej zamiast dokładnego zera pojawia się resztka numeryczna rzędu 10^-16. 
Macierz odwrotna jest bezużyteczna!'''

try:
    A_inv = np.linalg.inv(mA)
    print('A_inv =\n', A_inv.tolist())
except np.linalg.LinAlgError as blad:
    print('Błąd:', blad)

'''Wyznacznik jest tak mały, że komputer
intrepretuje go jako '0', czyli macierz jest osobliwa,
nie da się jej odwrócić.'''

def laplace_1(mA):
    suma = 0
    if np.size(mA, 1) == 1:
        return mA[0, 0]
    for i in range(np.size(mA, 1)):
        if i == 0:
            mA_2 = mA[1: , i + 1: ]
        elif i == np.size(mA, 1) - 1:
            mA_2 = mA[1: , : i]
        else:
            mA_2 = np.concatenate((mA[1: , 0 : i], mA[1: , i + 1: ]), axis=1)
        #print(mA_2)
        suma += mA[0, i] * (-1)**(i + 2) * laplace_1(mA_2)
    return suma

i = 0
mB = np.array([[1, 2, 3], [3, 4, 5], [7, 9, 2]])
print(laplace_1(mB))
#print(np.concatenate((mB[1: , 0 : max(0, i - 1)], mB[1: , i + 1: ])))


print('macierz z zadania:', laplace_1(mA))

#print(laplace_1(mB))


