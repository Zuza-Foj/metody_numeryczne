import numpy as np
from scipy.sparse import csr_matrix

def tridiag_martix(n):
    data = []
    indices = []
    indptr = []

    for i in range(n + 1):
        indices.extend([i - 1, i, i + 1])
        data.extend([-1, 4, -1])
        indptr.append(3 * i)

    A = csr_matrix((data, indices, indptr), shape=(n, n))
    return A.toarray()

print(tridiag_martix(5))
