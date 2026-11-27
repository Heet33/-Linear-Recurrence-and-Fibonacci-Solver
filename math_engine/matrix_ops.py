"""From-scratch matrix operations. Matrices are lists of lists."""
def shape(A):
    if not A or not A[0]:
        raise ValueError("Matrix must be non-empty")
    n = len(A[0])
    if any(len(row) != n for row in A):
        raise ValueError("Matrix rows must have equal length")
    return len(A), n

def identity(n):
    if n <= 0: raise ValueError("size must be positive")
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

def matmul(A, B):
    ar, ac = shape(A); br, bc = shape(B)
    if ac != br: raise ValueError("Incompatible matrix dimensions")
    C = [[0 for _ in range(bc)] for _ in range(ar)]
    for i in range(ar):
        for k in range(ac):
            for j in range(bc):
                C[i][j] += A[i][k] * B[k][j]
    return C

def matrix_power(A, exponent):
    n, m = shape(A)
    if n != m: raise ValueError("Matrix must be square")
    if exponent < 0: raise ValueError("Exponent must be non-negative")
    result, base, e = identity(n), [row[:] for row in A], exponent
    while e:
        if e & 1: result = matmul(result, base)
        base = matmul(base, base)
        e >>= 1
    return result

def matrix_vector(A, v):
    r, c = shape(A)
    if c != len(v): raise ValueError("Incompatible vector dimension")
    return [sum(A[i][j] * v[j] for j in range(c)) for i in range(r)]

def determinant(A):
    n, m = shape(A)
    if n != m: raise ValueError("Matrix must be square")
    M = [list(map(complex, row)) for row in A]
    det, sign = 1+0j, 1
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < 1e-12: return 0
        if pivot != col: M[col], M[pivot] = M[pivot], M[col]; sign *= -1
        p = M[col][col]; det *= p
        for r in range(col+1, n):
            factor = M[r][col] / p
            for j in range(col+1, n): M[r][j] -= factor * M[col][j]
            M[r][col] = 0
    value = det * sign
    return value.real if abs(value.imag) < 1e-10 else value

def gaussian_solve(A, b, tol=1e-12):
    n, m = shape(A)
    if n != m or len(b) != n: raise ValueError("Expected square A and matching b")
    M = [list(map(complex, A[i])) + [complex(b[i])] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < tol: raise ValueError("Singular matrix")
        M[col], M[pivot] = M[pivot], M[col]
        p = M[col][col]
        M[col] = [x/p for x in M[col]]
        for r in range(n):
            if r == col: continue
            factor = M[r][col]
            M[r] = [M[r][j] - factor*M[col][j] for j in range(n+1)]
    result = [M[i][-1] for i in range(n)]
    return [x.real if abs(x.imag) < 1e-10 else x for x in result]

def inverse(A):
    n, m = shape(A)
    if n != m: raise ValueError("Matrix must be square")
    M = [list(map(complex, A[i])) + [complex(x) for x in identity(n)[i]] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < 1e-12: raise ValueError("Singular matrix")
        M[col], M[pivot] = M[pivot], M[col]
        p = M[col][col]; M[col] = [x/p for x in M[col]]
        for r in range(n):
            if r != col:
                factor = M[r][col]
                M[r] = [M[r][j] - factor*M[col][j] for j in range(2*n)]
    result = [row[n:] for row in M]
    return [[x.real if abs(x.imag) < 1e-10 else x for x in row] for row in result]

def gram_schmidt(vectors, tol=1e-12):
    """Orthonormalize vectors supplied as rows."""
    basis = []
    for vector in vectors:
        v = [complex(x) for x in vector]
        for q in basis:
            dot = sum(v[i] * q[i].conjugate() for i in range(len(v)))
            v = [v[i] - dot*q[i] for i in range(len(v))]
        norm = sum(abs(x)**2 for x in v)**0.5
        if norm < tol: continue
        q = [x/norm for x in v]
        basis.append(q)
    return [[x.real if abs(x.imag) < 1e-10 else x for x in row] for row in basis]
