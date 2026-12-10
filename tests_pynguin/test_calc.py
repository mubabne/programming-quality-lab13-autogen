#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_49 = calc_.gpa(scores={False})
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.scholarship(gpa_val=False, credits=5112, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_0)


def test_2():
    var_0 = calc_.scholarship(gpa_val=False, credits=5112, has_violation=())
    assert var_0 == 0


def test_3():
    var_0 = calc_.scholarship(gpa_val=False, credits=439, has_violation="EH{q`\\@2|")
    assert var_0 == 0
    var_1 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_1 == 0


def test_4():
    var_49 = calc_.gpa(scores={False})
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_52 = calc_.scholarship(gpa_val=var_49, credits=var_49, has_violation=var_49)
    assert var_52 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3357.64, lab=(), quiz1=var_49, quiz2=var_52, exam=[False, -1708.61, 3.8]
        )


def test_5():
    var_64 = calc_.gpa(scores=b"\x05/")
    assert var_64 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-1, "^&J1J[2j4B!<#M$pP^ "])


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"L\xfa*\x17?]\xf0\xd4\n\x16\x87")


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-440.21, credits=[True], has_violation=("]",))


def test_8():
    var_0 = set()
    with pytest.raises(ValueError):
        calc_.total_score(att=-2158.17, lab=var_0, quiz1=None, quiz2=var_0, exam=var_0)


def test_9():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=221, quiz1=var_0, quiz2=var_0, exam=True)


@pytest.mark.xfail(strict=True)
def test_10():
    var_72 = calc_.letter_grade(score=90)
    assert var_72 == "A"
    calc_.gpa(scores=complex(-846.906, 1037.79))


@pytest.mark.xfail(strict=True)
def test_11():
    calc_.gpa(scores=[2, 60, "X<h+h)tir\\z"])


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=90, credits=calc_.gpa, has_violation=int)
