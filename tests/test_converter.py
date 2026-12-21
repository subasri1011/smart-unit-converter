import pytest

from converter import convert_length, convert_weight, convert_temperature


def test_kilometers_to_meters():
    assert convert_length(2, "km", "m") == pytest.approx(2000)


def test_inches_to_centimeters():
    assert convert_length(10, "inch", "cm") == pytest.approx(25.4)


def test_kg_to_pounds():
    assert convert_weight(1, "kg", "lb") == pytest.approx(2.20462262)


def test_grams_to_kilograms():
    assert convert_weight(500, "g", "kg") == pytest.approx(0.5)


def test_celsius_to_fahrenheit():
    assert convert_temperature(100, "C", "F") == pytest.approx(212)


def test_celsius_to_kelvin():
    assert convert_temperature(0, "C", "K") == pytest.approx(273.15)


def test_rejects_temperature_below_absolute_zero():
    with pytest.raises(ValueError, match="absolute zero"):
        convert_temperature(-1, "K", "C")


def test_rejects_unknown_length_unit():
    with pytest.raises(ValueError, match="Unknown length unit"):
        convert_length(5, "mile", "m")


def test_rejects_unknown_weight_unit():
    with pytest.raises(ValueError, match="Unknown weight unit"):
        convert_weight(5, "stone", "kg")
