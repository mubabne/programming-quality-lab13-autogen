#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_24 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=[])
    assert var_24 == 0


def test_1():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_44 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_44 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_2():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_24 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=dict)
    assert var_24 == 0


def test_3():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_43 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_4():
    var_0 = lambda *args, **kwargs: "-wx08S!LvBY1"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=911, lab=complex(-83.0, 3202.0), quiz1=2262, quiz2=[], exam=var_0
        )


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x0e\x13L\xf8")


def test_6():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_43 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_43 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1460.98, credits="", has_violation=var_43)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[80, True, -259.77])


def test_8():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_44 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_44 == 0
    var_47 = calc_.letter_grade(score=90)
    assert var_47 == "A"


def test_9():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = True
    var_51 = calc_.total_score(
        att=var_50, lab=var_0, quiz1=var_50, quiz2=var_50, exam=var_0
    )
    assert var_51 == pytest.approx(7.0, abs=0.01, rel=0.01)
    var_61 = int
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_51, credits=var_61, has_violation=None)


def test_10():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_44 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_44 == 0


def test_11():
    var_61 = list
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-20.6, lab=[-1], quiz1={"B": "qbAo"}, quiz2=var_61, exam=var_61
        )


def test_12():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=-84, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_13():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_24 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=[])
    assert var_24 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"<<\xb5'\x91\x9d\xaaPj\xabp\\\x1b\x95!")


def test_14():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=-3247.39,
            quiz2=lambda *args, **kwargs: False,
            exam=var_0,
        )


def test_15():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-1661.56, has_violation=var_0)


def test_16():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = hash
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=1070, quiz1=var_50, quiz2=140.05, exam=None)


def test_17():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=var_0, quiz1=2648.69, quiz2=var_0, exam=var_0)


def test_18():
    var_0 = calc_.gpa(scores=[False])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=760, exam=var_0)


def test_19():
    var_0 = -282
    var_50 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_50, lab=var_50, quiz1=var_50, quiz2=var_50, exam=var_0
        )


def test_20():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = False
    var_51 = calc_.total_score(
        att=var_50, lab=var_50, quiz1=var_50, quiz2=var_50, exam=var_0
    )
    assert var_51 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_61 = calc_.scholarship(gpa_val=var_51, credits=var_0, has_violation=b"gY\x97\\")
    assert var_61 == 0
    var_73 = calc_.total_score(
        att=var_51, lab=False, quiz1=var_50, quiz2=var_51, exam=var_61
    )
    assert var_73 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_76 = calc_.scholarship(gpa_val=var_73, credits=var_73, has_violation=None)
    assert var_76 == 50


def test_21():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_50, lab=var_0, quiz1=var_0, quiz2=-553, exam=var_0)


def test_22():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_50, lab=var_50, quiz1=var_0, quiz2=var_0, exam=513.65)


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = calc_.gpa(scores=b"K")
    assert var_0 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_50 = False
    var_51 = calc_.total_score(
        att=var_50, lab=var_50, quiz1=var_50, quiz2=var_50, exam=var_0
    )
    assert var_51 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_61 = calc_.scholarship(gpa_val=var_51, credits=277.23, has_violation=set())
    assert var_61 == 0
    var_73 = calc_.total_score(
        att=var_51, lab=False, quiz1=var_50, quiz2=var_51, exam=var_61
    )
    assert var_73 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_76 = calc_.scholarship(gpa_val=var_73, credits=var_73, has_violation=None)
    assert var_76 == 50
    var_79 = calc_.scholarship(gpa_val=var_73, credits=var_76, has_violation=False)
    assert var_79 == 100
    var_80 = str
    calc_.scholarship(gpa_val=var_80, credits=var_76, has_violation=332.9)
