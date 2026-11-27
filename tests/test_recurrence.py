import numpy as np
import pytest
from math_engine.recurrence import term_loop, term_dp, term_matrix, companion_matrix

@pytest.mark.parametrize("fn",[term_loop,term_dp,term_matrix])
def test_fibonacci_normal(fn):
    assert fn([1,1],[0,1],10)==55

@pytest.mark.parametrize("fn",[term_loop,term_dp,term_matrix])
def test_recurrence_edge_initial_term(fn):
    assert fn([1,1],[0,1],0)==0

@pytest.mark.parametrize("fn",[term_loop,term_dp,term_matrix])
def test_matrix_method_library_validation(fn):
    assert fn([1,1],[0,1],20)==6765

def test_tribonacci():
    assert term_matrix([1,1,1],[0,0,1],10)==81

def test_large_index_modular():
    assert term_matrix([1,1],[0,1],1_000_000,1_000_000_007)==918091266

def test_bad_initial_length():
    with pytest.raises(ValueError): term_matrix([1,1],[0],5)

def test_companion_matrix():
    assert companion_matrix([2,3,4])==[[2,3,4],[1,0,0],[0,1,0]]
