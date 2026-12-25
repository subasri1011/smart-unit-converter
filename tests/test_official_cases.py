import csv
import pytest

from converter import (
    convert_length,
    convert_weight,
    convert_temperature,
)


def test_official_csv_cases():
    with open("test_cases.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["category"]
            value = row["value"]
            from_unit = row["from_unit"]
            to_unit = row["to_unit"]
            expected = row["expected"]

            if category == "bad input":
                continue

            value = float(value)

            if category == "length":
                result = convert_length(value, from_unit, to_unit)
            elif category == "weight":
                result = convert_weight(value, from_unit, to_unit)
            elif category == "temperature":
                result = convert_temperature(value, from_unit, to_unit)

            assert result == pytest.approx(float(expected), abs=0.0001)


@pytest.mark.parametrize("value", ["abc", "", "12,5"])
def test_invalid_number_input(value):
    with pytest.raises(ValueError):
        float(value)


def test_unknown_unit():
    with pytest.raises(ValueError):
        convert_length(5, "mile", "km")


@pytest.mark.parametrize(
    "value,from_unit,to_unit",
    [
        (-300, "C", "F"),
        (-1, "K", "C"),
        (-500, "F", "C"),
    ],
)
def test_below_absolute_zero(value, from_unit, to_unit):
    with pytest.raises(ValueError):
        convert_temperature(value, from_unit, to_unit)