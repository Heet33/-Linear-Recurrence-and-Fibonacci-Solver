"""From-scratch characteristic polynomial and small-matrix eigenanalysis."""
import cmath
from .matrix_ops import shape, matmul, gaussian_solve, inverse

def characteristic_polynomial(A):
    """Return coefficients [1,c1,...,cn] of det(lambda I - A), via Faddeev-LeVerrier."""
    n, m = shape(A)
    if n != m: raise ValueError("Matrix must be square")
    B = [[complex(x) for x in row] for row in _identity(n)]
    coeffs = [1.0]
    for k in range(1, n+1):
        AB = _multiply(A, B)
        c = -sum(AB[i][i] for i in range(n))/k
        coeffs.append(c)
        B = [[AB[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
    return [_clean(x) for x in coeffs]

def _identity(n): return [[1 if i==j else 0 for j in range(n)] for i in range(n)]
def _multiply(A,B):
    n=len(A); m=len(B[0]); p=len(B)
    return [[sum(A[i][k]*B[k][j] for k in range(p)) for j in range(m)] for i in range(n)]
def _clean(x): return x.real if abs(x.imag)<1e-10 else x

def polynomial_roots(coeffs, tol=1e-12, max_iter=5000):
    """Durand-Kerner root solver for monic polynomials; no numerical library used."""
    if len(coeffs) < 2 or abs(complex(coeffs[0])-1)>tol:
        raise ValueError("Polynomial must be monic and non-constant")
    degree = len(coeffs)-1
    if degree == 1: return [-complex(coeffs[1])]
    radius = 1 + max(abs(complex(c)) for c in coeffs[1:])
    roots = [radius*cmath.exp(2j*cmath.pi*(i+0.25)/degree) for i in range(degree)]
    for _ in range(max_iter):
        max_delta = 0.0
        updated = roots[:]
        for i, z in enumerate(roots):
            p = complex(coeffs[0])
            for c in coeffs[1:]: p = p*z + complex(c)
            denom = 1+0j
            for j, other in enumerate(roots):
                if i != j: denom *= (z-other)
            if abs(denom) < 1e-24: denom += 1e-18+1e-18j
            delta = p/denom
            updated[i] = z-delta
            max_delta = max(max_delta, abs(delta))
        roots = updated
        if max_delta < tol: break
    roots.sort(key=lambda z: (round(z.real, 10), round(z.imag, 10)))
    return [_clean(z) for z in roots]

def eigenvector(A, eigenvalue, tol=1e-9):
    """Find one eigenvector by solving (A-lambda I)v=0 with a free variable."""
    n,m=shape(A)
    if n != m: raise ValueError("Matrix must be square")
    B=[[complex(A[i][j])-(eigenvalue if i==j else 0) for j in range(n)] for i in range(n)]
    # RREF with pivot tracking.
    row=0; pivots=[]
    for col in range(n):
        pivot=max(range(row,n), key=lambda r: abs(B[r][col]), default=row)
        if row>=n or abs(B[pivot][col])<tol: continue
        B[row],B[pivot]=B[pivot],B[row]
        p=B[row][col]; B[row]=[x/p for x in B[row]]
        for r in range(n):
            if r!=row:
                f=B[r][col]; B[r]=[B[r][j]-f*B[row][j] for j in range(n)]
        pivots.append(col); row+=1
        if row==n: break
    free=[c for c in range(n) if c not in pivots]
    if not free: raise ValueError("No eigenvector found; eigenvalue may be inaccurate")
    v=[0j]*n; v[free[0]]=1
    for r,pcol in enumerate(pivots): v[pcol]=-B[r][free[0]]
    norm=sum(abs(x)**2 for x in v)**0.5
    v=[x/norm for x in v]
    return [_clean(x) for x in v]

def diagonalize(A, tol=1e-7):
    values=polynomial_roots(characteristic_polynomial(A))
    if len(values)!=len(set(round(complex(x).real,7)+1j*round(complex(x).imag,7) for x in values)):
        raise ValueError("Repeated eigenvalues: simple diagonalisation is not guaranteed")
    vectors=[eigenvector(A,x) for x in values]
    S=[[vectors[col][row] for col in range(len(vectors))] for row in range(len(vectors))]
    D=[[values[i] if i==j else 0 for j in range(len(values))] for i in range(len(values))]
    # Verify S is invertible; inverse is also a from-scratch operation.
    inverse(S)
    return S,D,inverse(S),values

def closed_form(coefficients, initial):
    """Return roots and constants for a_n=sum(C_i*r_i**n), only for distinct roots."""
    roots=polynomial_roots([1]+[-x for x in coefficients])
    if len({round(complex(r).real,7)+1j*round(complex(r).imag,7) for r in roots}) != len(roots):
        raise ValueError("Repeated/near-repeated roots: simple-root closed form is not valid")
    k=len(roots)
    V=[[roots[j]**i for j in range(k)] for i in range(k)]
    constants=gaussian_solve(V, initial)
    return roots,constants
