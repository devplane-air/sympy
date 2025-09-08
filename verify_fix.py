#!/usr/bin/env python3
import sys
sys.path.insert(0, '/home/ubuntu/repos/sympy')

from sympy.physics.quantum.tensorproduct import TensorProduct as tp
from sympy.physics.quantum.tensorproduct import tensor_product_simp
from sympy.physics.paulialgebra import Pauli

def test_fix():
    print('=== Testing TensorProduct Power Fix ===')
    
    expr1 = tp(1, 1)**2
    result1_simp = tensor_product_simp(expr1)
    result1_expand = expr1.expand(tensorproduct=True)
    print(f'tp(1,1)**2:')
    print(f'  tensor_product_simp = {result1_simp}')
    print(f'  expand(tensorproduct=True) = {result1_expand}')
    print(f'  Expected: tp(1,1) = {tp(1,1)}')
    print()
    
    expr2 = tp(1, Pauli(3))**2
    result2_simp = tensor_product_simp(expr2)
    result2_expand = expr2.expand(tensorproduct=True)
    print(f'tp(1,Pauli(3))**2:')
    print(f'  tensor_product_simp = {result2_simp}')
    print(f'  expand(tensorproduct=True) = {result2_expand}')
    print(f'  Expected: tp(1,1) = {tp(1,1)}')
    print(f'  Pauli(3)**2 = {Pauli(3)**2}')

if __name__ == '__main__':
    test_fix()
