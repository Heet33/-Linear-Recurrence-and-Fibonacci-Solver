import numpy as np
import pytest
from math_engine.eigen import characteristic_polynomial, polynomial_roots, closed_form, diagonalize

def test_characteristic_fibonacci_normal():
    assert characteristic_polynomial([[1,1],[1,0]]) == [1,-1,-1]

def test_characteristic_edge_identity():
    assert characteristic_polynomial([[1,0],[0,1]]) == [1,-2,1]

def test_characteristic_numpy_validation():
    A=np.array([[2.,1.],[1.,2.]])
    got=characteristic_polynomial(A.tolist())
    assert np.allclose(got,[1,-4,3])

def test_fibonacci_roots_and_closed_form():
    roots, constants=closed_form([1,1],[0,1])
    assert sorted(round(complex(x).real,6) for x in roots)==[-0.618034,1.618034]
    assert abs(sum(constants[i]*roots[i]**10 for i in range(2))-55)<1e-6

def test_diagonalisation():
    S,D,Sinv,values=diagonalize([[1,1],[1,0]])
    A=np.array([[1,1],[1,0]],dtype=complex)
    assert np.allclose(np.array(S)@np.array(D)@np.array(Sinv),A)

def test_repeated_root_edge():
    with pytest.raises(ValueError): closed_form([2,-1],[1,2])
