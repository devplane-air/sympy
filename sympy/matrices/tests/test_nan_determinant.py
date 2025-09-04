import pytest
from sympy import Matrix, symbols, S

a = symbols('a')

def make_mat(n):
    return Matrix([[i + a*j for i in range(n)] for j in range(n)])

@pytest.mark.parametrize("n, expect_zero", [(1, False), (2, False), (3, True), (4, True), (5, True), (6, True)])
def test_affine_rank_matrix_det_nan_safe(n, expect_zero):
    M = make_mat(n)
    d = M.det()
    assert d is not S.NaN
    if expect_zero:
        assert d == 0

def test_explicit_n5_n6_no_error_no_nan():
    for n in (5, 6):
        d = make_mat(n).det()
        assert d is not S.NaN
        assert d == 0
