import math

import pytest

from calc import gpa, letter_grade, scholarship, total_score


def below(x):
    return math.nextafter(x, -math.inf)


def above(x):
    return math.nextafter(x, math.inf)


LAB_DEFECT = (
    "Known defect: total_score accepts lab in (40, 50]; spec requires "
    "ValueError for lab outside 0-40"
)


# ---------------------------------------------------------------------------
# letter_grade: math.nextafter ашигласан хилийн нарийвчлал
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "threshold, grade_below, grade_at",
    [
        (90, "B", "A"),
        (80, "C", "B"),
        (70, "D", "C"),
        (60, "F", "D"),
    ],
)
def test_letter_grade_threshold_float_neighbours(threshold, grade_below, grade_at):
    assert letter_grade(below(threshold)) == grade_below
    assert letter_grade(float(threshold)) == grade_at
    assert letter_grade(above(threshold)) == grade_at


def test_letter_grade_domain_edges_inside():
    assert letter_grade(below(100.0)) == "A"
    assert letter_grade(above(0.0)) == "F"


@pytest.mark.parametrize("score", [above(100.0), below(0.0)])
def test_letter_grade_domain_edges_outside_raise(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa: метаморф хамаарал
# ---------------------------------------------------------------------------

GPA_SAMPLES = [
    [100],
    [95, 85],
    [95, 85, 75, 65, 55],
    [59.99, 60, 89.99, 90],
    [0, 100, 70, 80.5, 61],
]


@pytest.mark.parametrize("scores", GPA_SAMPLES)
def test_gpa_invariant_under_permutation(scores):
    expected = gpa(scores)
    assert gpa(list(reversed(scores))) == pytest.approx(expected)
    assert gpa(scores[1:] + scores[:1]) == pytest.approx(expected)


@pytest.mark.parametrize("scores", GPA_SAMPLES)
@pytest.mark.parametrize("k", [2, 3, 7])
def test_gpa_invariant_under_replication(scores, k):
    assert gpa(scores * k) == pytest.approx(gpa(scores))


@pytest.mark.parametrize("threshold", [90, 80, 70, 60])
@pytest.mark.parametrize("others", [[], [100], [55, 95], [60, 70, 80, 90]])
def test_gpa_drop_just_below_threshold_reduces_by_one_over_n(threshold, others):
    # Нэг оноог хилээс яг доош буулгахад голч 1/n-ээр буурна
    base = others + [float(threshold)]
    lowered = others + [below(threshold)]
    n = len(base)
    assert gpa(base) - gpa(lowered) == pytest.approx(1 / n)


# ---------------------------------------------------------------------------
# scholarship: math.nextafter ашигласан хилийн нарийвчлал
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100 / 70 хил
        (3.8, 15, 100),
        (above(3.8), 15, 100),
        (below(3.8), 15, 70),
        (3.8, below(15.0), 70),
        (4.0, above(15.0), 100),
        (below(4.0), 15, 100),
        # 70 / 50 хил
        (3.4, 12, 70),
        (above(3.4), 12, 70),
        (below(3.4), 12, 50),
        (3.4, below(12.0), 50),
        # 50 / 0 хил
        (3.0, 0, 50),
        (above(3.0), 0, 50),
        (below(3.0), 0, 0),
        (below(3.0), 1000, 0),
        # Доод зах
        (above(0.0), 0, 0),
        (0.0, above(0.0), 0),
    ],
)
def test_scholarship_threshold_float_neighbours(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (above(4.0), 15),
        (below(0.0), 15),
        (3.5, below(0.0)),
    ],
)
def test_scholarship_just_outside_domain_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(below(4.0), 1000), (3.8, 15), (below(3.8), 15), (3.4, 12)],
)
def test_scholarship_violation_overrides_at_boundaries(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


# ---------------------------------------------------------------------------
# total_score: лабын хүчингүй утгын гэрээ
# ---------------------------------------------------------------------------

@pytest.mark.xfail(strict=True, reason=LAB_DEFECT)
def test_total_score_lab_50_with_zero_others_raises_pinned():
    # Үр дүн 50 тул инвариант шалгалт өнгөрдөг байсан; ValueError шаардлагатай
    with pytest.raises(ValueError):
        total_score(0, 50, 0, 0, 0)


@pytest.mark.xfail(strict=True, reason=LAB_DEFECT)
def test_total_score_lab_just_above_40_raises():
    with pytest.raises(ValueError):
        total_score(0, above(40.0), 0, 0, 0)


def test_total_score_lab_exactly_40_accepted():
    assert total_score(10, 40, 10, 10, 30) == 100
    assert total_score(0, 40.0, 0, 0, 0) == 40.0


def test_total_score_lab_just_below_40_accepted():
    lab = below(40.0)
    assert total_score(0, lab, 0, 0, 0) == lab
    result = total_score(10, lab, 10, 10, 30)
    assert 0 <= result <= 100


@pytest.mark.parametrize("lab", [below(0.0), above(50.0)])
def test_total_score_lab_far_outside_raises(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


@pytest.mark.parametrize(
    "args",
    [
        (above(10.0), 0, 0, 0, 0),
        (below(0.0), 0, 0, 0, 0),
        (0, 0, above(10.0), 0, 0),
        (0, 0, below(0.0), 0, 0),
        (0, 0, 0, above(10.0), 0),
        (0, 0, 0, below(0.0), 0),
        (0, 0, 0, 0, above(30.0)),
        (0, 0, 0, 0, below(0.0)),
    ],
)
def test_total_score_other_components_just_outside_raise(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.parametrize(
    "args, expected",
    [
        ((below(10.0), 0, 0, 0, 0), below(10.0)),
        ((0, 0, below(10.0), 0, 0), below(10.0)),
        ((0, 0, 0, below(10.0), 0), below(10.0)),
        ((0, 0, 0, 0, below(30.0)), below(30.0)),
        ((above(0.0), above(0.0), above(0.0), above(0.0), above(0.0)), 5 * above(0.0)),
    ],
)
def test_total_score_other_components_just_inside_accepted(args, expected):
    assert total_score(*args) == pytest.approx(expected)
