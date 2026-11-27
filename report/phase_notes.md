# Phase notes: Where is Linear Algebra used here and why does it work?

## Phase 1 — Mathematical model
A kth-order recurrence is converted into a first-order vector recurrence. For
a(n)=c1*a(n-1)+...+ck*a(n-k), define
x(n)=[a(n),a(n-1),...,a(n-k+1)]ᵀ. Then x(n)=M x(n-1), where M is the companion
matrix. Repeating the same transition gives x(n)=M^p x(start). This works
because matrix multiplication composes linear transformations.

## Phase 2 — Fast computation
Binary exponentiation computes M^p in O(log p) matrix multiplications. If the
current exponent is even, square the matrix; if odd, multiply it into the
answer. This is divide-and-conquer: M^(2q)=(M^q)^2 and
M^(2q+1)=M(M^q)^2.

## Phase 3 — Eigenvalues and closed form
An eigenvector v satisfies Mv=λv. If M has enough independent eigenvectors,
M=SDS⁻¹, where D contains eigenvalues. Therefore M^p=SD^pS⁻¹, and powers
become powers of scalar eigenvalues. For distinct characteristic roots,
a(n)=Σ Cᵢrᵢⁿ. Fibonacci has roots φ=(1+√5)/2 and ψ=(1−√5)/2, producing
F(n)=(φⁿ−ψⁿ)/√5.

## Phase 4 — Growth and benchmarking
The root with largest absolute value usually controls exponential growth:
|a(n)| is on the order of ρⁿ, where ρ=max|λᵢ|, unless its coefficient is zero
or cancellation occurs. Runtime plots compare O(n) iterative methods with
O(log n) matrix exponentiation. Benchmarks use modular arithmetic so n=10⁶
runs are practical and comparable; exact term queries remain available.

## Phase 5 — Database and application
SQLite stores recurrence definitions, exact computed terms as TEXT (to avoid
integer-size limits), and benchmark measurements. The application reads these
records back for history. The UI visualizes benchmark times with Matplotlib.
