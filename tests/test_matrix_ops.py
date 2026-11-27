import numpy as np
import pytest
from math_engine.matrix_ops import determinant, inverse, matrix_power, gram_schmidt, gaussian_solve

def test_determinant_normal():
    assert determinant([[1,2],[3,4]]) == pytest.approx(-2)

def test_determinant_edge_singular():
    assert determinant([[1,2],[2,4]]) == 0

def test_determinant_numpy_validation():
    A=[[2,1,3],[1,0,2],[4,1,8]]
    assert determinant(A) == pytest.approx(np.linalg.det(np.array(A)))

def test_inverse_normal():
    A=[[4,7],[2,6]]
    B=inverse(A)
    assert np.allclose(np.array(A)@np.array(B),np.eye(2))

def test_inverse_edge_singular():
    with pytest.raises(ValueError): inverse([[1,2],[2,4]])

def test_inverse_numpy_validation():
    A=[[3,1],[2,2]]
    assert np.allclose(inverse(A),np.linalg.inv(np.array(A)))

def test_matrix_power_normal():
    assert matrix_power([[1,1],[1,0]],5)==[[8,5],[5,3]]

def test_matrix_power_edge_zero():
    assert matrix_power([[2,3],[4,5]],0)==[[1,0],[0,1]]

def test_matrix_power_numpy_validation():
    A=np.array([[1,2],[3,4]])
    assert np.allclose(matrix_power(A.tolist(),4),np.linalg.matrix_power(A,4))

def test_gram_schmidt_normal():
    q=gram_schmidt([[1,1],[1,0]])
    assert len(q)==2
    assert np.allclose(np.array(q)@np.array(q).T,np.eye(2))

def test_gram_schmidt_edge_dependent():
    assert len(gram_schmidt([[1,2],[2,4]]))==1

def test_gaussian_solve_numpy_validation():
    A=np.array([[3.,2.],[1.,2.]])
    b=np.array([5.,5.])
    assert np.allclose(gaussian_solve(A.tolist(),b.tolist()),np.linalg.solve(A,b))
