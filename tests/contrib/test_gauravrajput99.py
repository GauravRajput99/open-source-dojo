import pytest

from dojo.contrib.gauravrajput99 import to_roman_number


def test_single_numerals():
    assert to_roman_number(1) == "I"
    assert to_roman_number(5) == "V"
    assert to_roman_number(1000) == "M"


def test_subtractive_pairs():
    assert to_roman_number(4) == "IV"
    assert to_roman_number(9) == "IX"
    assert to_roman_number(40) == "XL"
    assert to_roman_number(900) == "CM"


def test_a_full_year():
    assert to_roman_number(1994) == "MCMXCIV"
    assert to_roman_number(2026) == "MMXXVI"


def test_the_largest_number():
    assert to_roman_number(3999) == "MMMCMXCIX"


def test_zero_and_negatives_are_rejected():
    with pytest.raises(ValueError):
        to_roman_number(0)
    with pytest.raises(ValueError):
        to_roman_number(-3)


def test_numbers_over_3999_are_rejected():
    with pytest.raises(ValueError):
        to_roman_number(4000)
