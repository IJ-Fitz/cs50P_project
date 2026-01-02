import pytest

from app import square

def test_square():
    assert square(5) == 25
    assert square(10) == 100
    assert square(0) == 0

def test_neg_square():
    assert square(-2) == 4
    assert square(-5) == 25
    assert square(-10) == 100

def test_errors():
    with pytest.raises(TypeError):
        square("Chicken")