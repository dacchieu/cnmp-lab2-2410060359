import pytest
from divide import divide


def test_divide_positive():
    assert divide(10, 2) == 5


def test_divide_zero():
    with pytest.raises(ValueError):
        divide(5, 0)
