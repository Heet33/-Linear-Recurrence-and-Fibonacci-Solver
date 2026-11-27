"""Linear recurrence calculations."""
from .matrix_ops import matrix_power, matrix_vector

def companion_matrix(coefficients):
    k = len(coefficients)
    if k < 1: raise ValueError("At least one coefficient is required")
    M = [[0]*k for _ in range(k)]
    M[0] = list(coefficients)
    for i in range(1, k): M[i][i-1] = 1
    return M

def term_loop(coefficients, initial, n, modulus=None):
    k = len(coefficients)
    if len(initial) != k: raise ValueError("Initial term count must equal recurrence order")
    if n < 0: raise ValueError("n must be non-negative")
    if n < k: return initial[n] % modulus if modulus else initial[n]
    window = list(initial)
    for _ in range(k, n+1):
        value = sum(coefficients[j]*window[-1-j] for j in range(k))
        if modulus: value %= modulus
        window.append(value)
        window.pop(0)
    return window[-1]

def term_dp(coefficients, initial, n, modulus=None):
    k = len(coefficients)
    if len(initial) != k: raise ValueError("Initial term count must equal recurrence order")
    if n < 0: raise ValueError("n must be non-negative")
    if n < k: return initial[n] % modulus if modulus else initial[n]
    values = [x % modulus if modulus else x for x in initial]
    for i in range(k, n+1):
        value = sum(coefficients[j]*values[i-1-j] for j in range(k))
        values.append(value % modulus if modulus else value)
    return values[n]

def term_matrix(coefficients, initial, n, modulus=None):
    k = len(coefficients)
    if len(initial) != k: raise ValueError("Initial term count must equal recurrence order")
    if n < 0: raise ValueError("n must be non-negative")
    if n < k: return initial[n] % modulus if modulus else initial[n]
    # State at index k-1 is [a(k-1), a(k-2), ..., a(0)].
    state = list(reversed(initial))
    powered = matrix_power(companion_matrix(coefficients), n-(k-1))
    result = matrix_vector(powered, state)[0]
    return result % modulus if modulus else result

def benchmark(coefficients, initial, ns, modulus=1_000_000_007):
    import time
    rows = []
    methods = (("Plain loop", term_loop), ("Dynamic programming", term_dp), ("Matrix power", term_matrix))
    for n in ns:
        for label, fn in methods:
            start = time.perf_counter()
            value = fn(coefficients, initial, n, modulus)
            elapsed = time.perf_counter() - start
            rows.append({"n": int(n), "algorithm": label, "seconds": elapsed, "value_mod": int(value), "modulus": int(modulus)})
    return rows
