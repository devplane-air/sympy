from sympy import S, symbols
from sympy.core.exprtools import factor_terms

x = symbols('x')

def test_factor_terms_nan_sign_normalization_skip():
    expr = S.NaN*x + 2*x
    res = factor_terms(expr)
    assert res.has(x)
