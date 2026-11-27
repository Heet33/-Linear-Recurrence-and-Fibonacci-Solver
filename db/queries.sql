-- Save a recurrence
INSERT INTO recurrences(name, coefficients, initial_terms) VALUES (?, ?, ?);
-- Save a computed term
INSERT INTO computed_terms(recurrence_id, term_index, term_value, method) VALUES (?, ?, ?, ?);
-- Save a benchmark result
INSERT INTO benchmarks(recurrence_id, algorithm, n, elapsed_seconds, modulus, result_mod) VALUES (?, ?, ?, ?, ?, ?);
-- Recent terms
SELECT term_index, term_value, method, created_at FROM computed_terms WHERE recurrence_id=? ORDER BY id DESC LIMIT 20;
-- Benchmark history
SELECT algorithm, n, elapsed_seconds, modulus FROM benchmarks WHERE recurrence_id=? ORDER BY n, algorithm;
