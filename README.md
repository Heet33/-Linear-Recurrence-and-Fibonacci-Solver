# Linear Recurrence and Fibonacci Solver

A Python 3 application that solves Fibonacci, Tribonacci, and user-defined linear recurrences using a from-scratch matrix engine. It derives characteristic polynomials, estimates eigenvalues, builds closed-form expressions for recurrences with distinct roots, benchmarks three algorithms, plots results, and stores recurrences, computed terms, and benchmarks in SQLite.

## Features
- Fibonacci, Tribonacci, and custom recurrence definitions.
- Fast matrix exponentiation implemented from scratch.
- From-scratch Gaussian elimination, determinant, inverse, characteristic polynomial, Durand–Kerner roots, eigenvectors, and diagonalisation for small matrices.
- Closed-form expression when the characteristic roots are distinct.
- Dominant-eigenvalue growth-rate analysis.
- Runtime comparison: iterative loop, dynamic-programming table, and matrix power.
- SQLite persistence (CSV is not used as the application data store).
- Streamlit interface and Matplotlib plots.
- Unit tests: normal, edge, and library-validation cases for core operations.

## Requirements
- Python 3.10+
- NumPy (array/plot support and independent validation only)
- Matplotlib
- Streamlit
- pytest

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the app
```bash
streamlit run app/streamlit_app.py
```

The SQLite database is created automatically at `data/recurrences.db`.

## Run tests
```bash
pytest -q
```

## Example
For Fibonacci:
- Recurrence: `F(n) = 1*F(n-1) + 1*F(n-2)`
- Initial values: `0, 1`
- Characteristic polynomial: `r² - r - 1`
- Eigenvalues: `(1 + √5)/2` and `(1 - √5)/2`
- Closed form: `F(n) = (φⁿ - ψⁿ)/√5`

## Repository structure
```text
linear-recurrence-fibonacci-solver/
├── README.md
├── requirements.txt
├── .gitignore
├── math_engine/
│   ├── __init__.py
│   ├── matrix_ops.py
│   ├── recurrence.py
│   └── eigen.py
├── db/
│   ├── __init__.py
│   ├── database.py
│   ├── schema.sql
│   └── queries.sql
├── ds/
│   ├── __init__.py
│   └── structures.py
├── app/
│   ├── __init__.py
│   └── streamlit_app.py
├── tests/
│   ├── test_matrix_ops.py
│   ├── test_recurrence.py
│   └── test_eigen.py
├── report/
│   └── project_report.pdf
└── data/
    └── .gitkeep
```

## Database
The app stores:
- `recurrences`: recurrence name, coefficients, initial terms, creation time.
- `computed_terms`: requested index, exact value (as text to support large integers), recurrence ID.
- `benchmarks`: algorithm, n, elapsed seconds, modulus and recurrence ID.

## Important implementation notes
1. The algorithms in `math_engine/` are written from scratch. NumPy/SciPy/sklearn are not used to perform core operations.
2. NumPy is used in tests to independently validate selected results, and Matplotlib is used for plotting.
3. For fair benchmarks up to n=1,000,000, computations use a modulus (default `1_000_000_007`) so all methods operate on bounded-size integers. Exact values are still supported for individual term queries.
4. The iterative loop uses O(1) memory; dynamic programming stores all terms and uses O(n) memory; matrix exponentiation uses O(log n) matrix multiplications.
5. Closed-form output is supported when the characteristic polynomial has distinct roots. Repeated/defective roots require generalized terms such as `n*r^n` and are identified rather than incorrectly reported as a simple-root formula.
6. Eigenanalysis is intended for small recurrence orders (up to 6). Numerical roots are approximations; nearly repeated roots may need higher precision.
7. The "Where is Linear Algebra used here and why does it work?" phase note is included in the final report.

## Suggested Git workflow
Each member should commit their work regularly:
```bash
git add .
git commit -m "Implement matrix operations"
git push
```
Suggested branches: `feature/math-engine`, `feature/database`, `feature/ui`, `feature/tests-docs`.
