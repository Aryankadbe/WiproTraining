import pytest
# def f():
#     return 3

# def test_function():
#     assert f()==3

# def inc(x):
#     return x+1

# def test_answer():
#     assert inc(3)==4

#------------------Assertion errors ------
#Comparison error

# import numpy as np

# def test_floats():
#     assert (0.1+ 0.2)== pytest.approx(0.3)

# def test_arrays():
#     a = np.array([1.0, 2.0, 3.0])
#     b = np.array([1.0, 2.0001, 3.0])
#     assert a == pytest.approx(b)

# def test_zero_division():
#     with pytest.raises(ValueError):
#         1 / 0


# def test_recursion_depth():
#     with pytest.raises(RuntimeError) as excinfo:

#         def f():
#             f()

#         f()
#     assert "maximum recursion" in str(excinfo.value)

# def test_foo_not_implemented():
#     def foo():
#         raise NotImplementedError

#     with pytest.raises(RuntimeError) as excinfo:
#         foo()
#     assert excinfo.type is RuntimeError

# def setup_module(module):
#     print("\nSetup module")
 
# def teardown_module(module):
#     print("\nTeardown module")
 
# def test_one():
#     assert True
 
# def test_two():
#     assert True

def setup_function():
    print("\n[SETUP] Before test")

def teardown_function():
    print("[TEARDOWN] After test")

def test_add():
    print("Running test_add")
    assert 2+3 == 5

def test_sub():
    print("Running test_sub")
    assert 5-2 ==3