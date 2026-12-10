# AI 2

Assistant: Anthropic Claude Code
CLI version: 2.1.337
Date: 2026-12-10 (Asia/Ulaanbaatar)

## Initial prompt

Write a pytest test suite for the complete calc.py module below. The module docstring is the specification and has priority over the implementation. Include normal paths, boundary values and invalid numeric inputs, using parametrization where useful. Do not change the module, and do not mark tests xfail initially: disagreements should be visible on the first run. Restrict expectations to documented behavior and finite numeric inputs. Return only the complete Python test file, with no Markdown fences or explanation. Do not use tools, delegate work, or read any other files.

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam

```


Model reported by CLI: claude-opus-5-5
Initial response: one model turn; no tools enabled. The initial test file is preserved in the baseline commit.


## Coverage iteration

Date: 2026-12-10 (Asia/Ulaanbaatar)

Coverage iteration for the same calc.py module (source and previous test file are below). The real initial run collected 175 tests: 168 passed, 7 failed. Line coverage was 39/39 = 100.0%, branch coverage 30/30 = 100.0%; term-missing has no missing lines. Do not pretend there is a coverage gap. The four invalid-lab cases 40.01,41,45,50 did not raise; total_score(10,50,10,10,30), (10,45,10,10,30), (10,40.5,10,10,30) returned 110,105,100.5. These are code defects under the docstring, so all seven existing failing cases will be retained with strict xfail. No initial expectation contradicted the spec.

Write an ADDITIONAL small test_iteration.py file, not a replacement. Improve boundary precision using math.nextafter at letter-grade and scholarship thresholds, add a GPA metamorphic relation, and strengthen the invalid-lab contract: the original invariant-only case total_score(0,50,0,0,0) passes even though ValueError is required. Include a pinned test for that case and an immediate float above lab=40, with xfail(strict=True, reason=...) because they expose the known implementation defect. Leave unrelated paths as ordinary passing tests. Use short natural Mongolian comments only if needed. Do not change calc.py, use tools, or delegate. Return only the complete additional Python file, no fences or explanation.

The unchanged module and full initial test file were also included in the request.


Iteration model reported by CLI: claude-opus-5-5
Iteration response: one model turn; no tools enabled.

