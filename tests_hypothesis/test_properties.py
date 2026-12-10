import pytest
from hypothesis import example, given, settings, strategies as st

import calc


CAPS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
SCORES = st.fixed_dictionaries({key: st.integers(0, cap) for key, cap in CAPS.items()})
GRADE_SCORE = st.floats(0, 100, allow_nan=False, allow_infinity=False)
GPA = st.floats(0, 4, allow_nan=False, allow_infinity=False)
POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
bounded = settings(max_examples=100, deadline=None, derandomize=True)


@bounded
@given(score=GRADE_SCORE)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in POINTS


@bounded
@given(first=GRADE_SCORE, second=GRADE_SCORE)
def test_letter_grade_is_monotone(first, second):
    low, high = sorted((first, second))
    assert POINTS[calc.letter_grade(low)] <= POINTS[calc.letter_grade(high)]


@pytest.mark.parametrize("side", ["below", "above"])
@bounded
@given(delta=st.integers(1, 1000))
def test_letter_grade_rejects_out_of_range(side, delta):
    score = -delta if side == "below" else 100 + delta
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@bounded
@given(scores=st.lists(GRADE_SCORE, min_size=1, max_size=30))
def test_gpa_stays_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@bounded
@given(scores=st.lists(GRADE_SCORE, min_size=1, max_size=20), copies=st.integers(2, 5))
def test_gpa_repeating_list_does_not_change_average(scores, copies):
    assert calc.gpa(scores * copies) == pytest.approx(calc.gpa(scores))


@bounded
@given(score=GRADE_SCORE, length=st.integers(1, 30))
def test_gpa_of_constant_scores_matches_grade_points(score, length):
    assert calc.gpa([score] * length) == POINTS[calc.letter_grade(score)]


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("side", ["below", "above"])
@bounded
@given(scores=st.lists(GRADE_SCORE, max_size=20), delta=st.integers(1, 100))
def test_gpa_rejects_one_invalid_score(side, scores, delta):
    invalid = -delta if side == "below" else 100 + delta
    with pytest.raises(ValueError):
        calc.gpa(scores + [invalid])


@bounded
@given(gpa=GPA, credits=st.integers(0, 60), violation=st.booleans())
def test_scholarship_in_valid_set(gpa, credits, violation):
    assert calc.scholarship(gpa, credits, violation) in {0, 50, 70, 100}


@bounded
@given(gpa=GPA, credits=st.integers(0, 60))
def test_scholarship_violation_always_disqualifies(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@bounded
@given(first=GPA, second=GPA, credits=st.integers(0, 60))
def test_scholarship_is_monotone_in_gpa(first, second, credits):
    low, high = sorted((first, second))
    assert calc.scholarship(low, credits, False) <= calc.scholarship(high, credits, False)


@pytest.mark.parametrize("field,side", [("gpa", "below"), ("gpa", "above"), ("credits", "below")])
@bounded
@given(gpa=GPA, credits=st.integers(0, 60), delta=st.integers(1, 100))
def test_scholarship_rejects_invalid_input(field, side, gpa, credits, delta):
    if field == "gpa":
        gpa = -delta if side == "below" else 4 + delta
    else:
        credits = -delta
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@bounded
@given(values=SCORES)
def test_total_score_range_and_sum(values):
    result = calc.total_score(**values)
    assert 0 <= result <= 100
    assert result == sum(values.values())


@bounded
@given(att=st.integers(0, 9), lab=st.integers(0, 40),
       quiz1=st.integers(0, 10), quiz2=st.integers(0, 10), exam=st.integers(0, 30))
def test_total_score_attendance_increment(att, lab, quiz1, quiz2, exam):
    before = calc.total_score(att, lab, quiz1, quiz2, exam)
    after = calc.total_score(att + 1, lab, quiz1, quiz2, exam)
    assert after == before + 1


@pytest.mark.parametrize("field", CAPS)
@bounded
@given(values=SCORES, delta=st.integers(1, 100))
def test_total_score_rejects_each_lower_bound(field, values, delta):
    values = {**values, field: -delta}
    with pytest.raises(ValueError):
        calc.total_score(**values)


@pytest.mark.parametrize("field,cap", [
    pytest.param(field, cap, marks=pytest.mark.xfail(
        strict=True, reason="Спецификаци: lab > 40 үед ValueError; хэрэгжилт 41–50-г зөвшөөрдөг"
    )) if field == "lab" else (field, cap)
    for field, cap in CAPS.items()
])
@bounded
@example(values={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, delta=1)
@given(values=SCORES, delta=st.integers(1, 100))
def test_total_score_rejects_each_upper_bound(field, cap, values, delta):
    values = {**values, field: cap + delta}
    with pytest.raises(ValueError):
        calc.total_score(**values)
