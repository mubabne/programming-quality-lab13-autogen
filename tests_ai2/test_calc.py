import pytest

import calc
from calc import gpa, letter_grade, scholarship, total_score

KNOWN_LAB_BUG = pytest.mark.xfail(
    strict=True, reason="Спецификациар lab > 40 хүчингүй; хэрэгжилт 40–50 завсарт зөвшөөрдөг"
)



@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (99.99, "A"),
        (95, "A"),
        (90.01, "A"),
        (90, "A"),
        (90.0, "A"),
        (89.99, "B"),
        (85, "B"),
        (80.01, "B"),
        (80, "B"),
        (79.99, "C"),
        (75, "C"),
        (70.01, "C"),
        (70, "C"),
        (69.99, "D"),
        (65, "D"),
        (60.01, "D"),
        (60, "D"),
        (59.99, "F"),
        (30, "F"),
        (0.01, "F"),
        (0, "F"),
        (0.0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-0.01, -1, -50, -1000, 100.01, 101, 150, 1000],
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)



@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([79.99], 2.0),
        ([70], 2.0),
        ([69.99], 1.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90, 90, 90], 4.0),
        ([0, 0, 0], 0.0),
        ([100, 0], 2.0),
        ([90, 80, 70], 3.0),
        ([90, 90, 80], 11 / 3),
        ([100, 59.99, 60], 5 / 3),
    ],
)
def test_gpa_average_of_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -0.01],
        [100.01, 80],
        [50, 60, 70, 1000],
    ],
)
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


def test_gpa_result_within_0_and_4():
    for scores in ([0], [100], [55, 65, 75, 85, 95], [59.99, 60, 89.99, 90]):
        result = gpa(scores)
        assert 0 <= result <= 4



@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 30, 100),
        (4.0, 15, 100),
        (3.8, 15, 100),
        (3.9, 20, 100),
        (3.8, 14, 70),
        (4.0, 12, 70),
        (3.4, 12, 70),
        (3.79, 15, 70),
        (3.79, 100, 70),
        (3.5, 13, 70),
        (4.0, 11, 50),
        (3.8, 0, 50),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.39, 30, 50),
        (3.0, 0, 50),
        (3.0, 15, 50),
        (3.2, 5, 50),
        (2.99, 30, 0),
        (2.99, 0, 0),
        (2.0, 15, 0),
        (0, 0, 0),
        (0.0, 100, 0),
    ],
)
def test_scholarship_without_violation(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 30),
        (3.8, 15),
        (3.4, 12),
        (3.0, 0),
        (2.0, 10),
        (0, 0),
    ],
)
def test_scholarship_with_violation_is_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (100, 15),
        (3.5, -1),
        (3.5, -0.5),
        (3.5, -100),
        (-1, -1),
        (4.5, -1),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(0, 0), (4, 0), (0.0, 1000), (4.0, 1000)],
)
def test_scholarship_boundary_inputs_accepted(gpa_val, credits):
    assert scholarship(gpa_val, credits, False) in (0, 50, 70, 100)



@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (8, 35, 7, 9, 25, 84),
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
        (0.01, 0.01, 0.01, 0.01, 0.01, 0.05),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize("att", [-0.01, -1, 10.01, 11, 100])
def test_total_score_attendance_out_of_range_raises(att):
    with pytest.raises(ValueError):
        total_score(att, 20, 5, 5, 15)


@pytest.mark.parametrize("lab", [
    -0.01, -1,
    pytest.param(40.01, marks=KNOWN_LAB_BUG),
    pytest.param(41, marks=KNOWN_LAB_BUG),
    pytest.param(45, marks=KNOWN_LAB_BUG),
    pytest.param(50, marks=KNOWN_LAB_BUG),
    50.01, 100,
])
def test_total_score_lab_out_of_range_raises(lab):
    with pytest.raises(ValueError):
        total_score(5, lab, 5, 5, 15)


@pytest.mark.parametrize("quiz1", [-0.01, -1, 10.01, 11, 100])
def test_total_score_quiz1_out_of_range_raises(quiz1):
    with pytest.raises(ValueError):
        total_score(5, 20, quiz1, 5, 15)


@pytest.mark.parametrize("quiz2", [-0.01, -1, 10.01, 11, 100])
def test_total_score_quiz2_out_of_range_raises(quiz2):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, quiz2, 15)


@pytest.mark.parametrize("exam", [-0.01, -1, 30.01, 31, 100])
def test_total_score_exam_out_of_range_raises(exam):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, 5, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        pytest.param(10, 50, 10, 10, 30, marks=KNOWN_LAB_BUG),
        pytest.param(10, 45, 10, 10, 30, marks=KNOWN_LAB_BUG),
        pytest.param(10, 40.5, 10, 10, 30, marks=KNOWN_LAB_BUG),
        (0, 50, 0, 0, 0),
    ],
)
def test_total_score_never_returns_above_100(att, lab, quiz1, quiz2, exam):
    """Буцаасан оноо үргэлж 0–100 байна."""
    try:
        result = total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100, (
        f"total_score({att}, {lab}, {quiz1}, {quiz2}, {exam}) returned {result}"
    )


@pytest.mark.parametrize("att", [0, 10])
@pytest.mark.parametrize("lab", [0, 40])
@pytest.mark.parametrize("quiz1", [0, 10])
@pytest.mark.parametrize("quiz2", [0, 10])
@pytest.mark.parametrize("exam", [0, 30])
def test_total_score_all_boundary_combinations_within_range(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)


def test_module_exposes_documented_functions():
    for name in ("letter_grade", "gpa", "scholarship", "total_score"):
        assert callable(getattr(calc, name))
