import pytest

import calc


@pytest.mark.parametrize("score,expected", [
    (0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"), (70, "C"),
    (79.99, "C"), (80, "B"), (89.99, "B"), (90, "A"), (100, "A"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("scores,expected", [
    ([95, 85, 75, 65, 55], 2.0), ([100], 4.0), ([0], 0.0),
])
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("gpa,credits,violation,expected", [
    (4, 15, False, 100), (3.8, 15, False, 100),
    (3.8, 14, False, 70), (3.4, 12, False, 70),
    (3.4, 11, False, 50), (3.0, 0, False, 50),
    (4, 15, True, 0),
])
def test_scholarship_thresholds(gpa, credits, violation, expected):
    assert calc.scholarship(gpa, credits, violation) == expected


@pytest.mark.parametrize("gpa,credits", [(-0.1, 15), (4.1, 15), (3.5, -1)])
def test_scholarship_invalid(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize("values,expected", [
    ((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100),
    ((2.5, 10.5, 4.5, 6.5, 15.5), 39.5),
])
def test_total_score_valid(values, expected):
    assert calc.total_score(*values) == pytest.approx(expected)


@pytest.mark.parametrize("field,value", [
    (0, -1), (0, 11), (1, -1),
    pytest.param(1, 41, marks=pytest.mark.xfail(
        strict=True, reason="Спецификациар lab=41 хүчингүй; хэрэгжилт ValueError өгөхгүй"
    )),
    (1, 51),
    (2, -1), (2, 11), (3, -1), (3, 11), (4, -1), (4, 31),
])
def test_total_score_invalid(field, value):
    values = [0, 0, 0, 0, 0]
    values[field] = value
    with pytest.raises(ValueError):
        calc.total_score(*values)


def test_gpa_empty_list_is_invalid():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_scholarship_below_minimum_gpa_has_no_award():
    assert calc.scholarship(2.99, 30, False) == 0
