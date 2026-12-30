import pytest

from dojo.numbers import lcm
from dojo.text import truncate

def test_lcm_of_two_numbers_gr():
    assert lcm(12, 18) == 36

def test_lcm_is_zero_when_either_is_zero_gr():
    assert lcm(0, 9) == 0
    assert lcm(7, 0) == 0


def test_lcm_ignores_the_sign_gr():
    assert lcm(-6, 8) == 24

