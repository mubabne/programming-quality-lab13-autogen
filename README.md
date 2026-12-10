# Лаборатори 13 — Автомат тест үүсгэлт

Нэр: Ч. Мөнхбаяр  
Оюутны код: B242270045  
Хичээл: F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест

## Орчин

Windows 11 дээр тусдаа `venv` ашигласан. WSL дистрибуц суулгаагүй тул Windows-д тохируулж ажиллуулсан. `python --version`-ийн бодит гаралт:

```text
Python 3.13.15
```

`python -m pip freeze | Select-String 'pynguin|hypothesis|pytest|mutmut'`:

```text
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Бүтэн хувилбарууд [results/pip-freeze.txt](results/pip-freeze.txt), орчны мэдээлэл [results/environment.txt](results/environment.txt)-д бий. `calc.py`, `requirements.txt`, `pyproject.toml`, `covpct.py` нь Starter хувилбар хэвээр.

## A. Pynguin

`PYNGUIN_DANGER_AWARE=1`, `--maximum-search-time 60 --seed 270045` тохиргоогоор ажиллуулсан. [Үүсгэлтийн гаралт](results/pynguin-run.txt)-д дөрвөн test-case timeout гарсан ч процесс 0 кодоор дуусч, тестийн файл үүссэн. Тохиргоо, хайлтын статистик [results/pynguin-search/](results/pynguin-search/)-д хадгалагдсан.

[Тестийн гаралт](results/pytest-pynguin.txt): **23 passed, 1 xfailed**, нийт 24 тест. [covpct.py-ийн гаралт](results/coverage-pynguin.txt): **Line 38/39 = 97.4%, Branch 29/30 = 96.7%**. pytest-cov-ийн `Cover=97%` нь мөр, салааг нийлүүлсэн үзүүлэлт тул хүснэгтэд түүнийг шууд ашиглаагүй.

Үүссэн тестээс уншсан гурван жишээ:

- `test_1`: `gpa(b"K") == 2.0` гэж хадгалсан. `bytes`-ийн `K` нь давтах үед 75 болж, C дүнгийн 2 оноо гардаг. Энэ нь ердийн оюутны онооны жагсаалтаас өөр, одоогийн Python зан төлөвийг тэмдэглэсэн regression assertion.
- `test_3`: `gpa([False])`-ийн 0.0 гаралтыг `total_score`-ийн бүх аргумент болгож, нийлбэр 0.0 гэдгийг шалгадаг. `False`-ийг 0 гэж ашигласан нь хүний сонгох ойлгомжтой зааг утгуудаас ялгаатай.
- `test_20`: хэд хэдэн функцийн гаралтыг дараагийн функцийн оролтод дамжуулж, `scholarship(4.0, 4.0, None) == 50` зэрэг одоогийн үр дүнг assert хийсэн. `var_0`, `var_51` зэрэг нэр нь зорилгыг тайлбарлахгүй тул regression холбоосыг гараар унших шаардлагатай.

`test_23`-д Pynguin өөрөө `@pytest.mark.xfail(strict=True)` тавьсан. [Тэмдэглэгээг түр үл тоосон оношилгоо](results/pynguin-typeerror.txt)-нд `scholarship(gpa_val=str, credits=50, has_violation=332.9)` нь `calc.py:46` дээр `TypeError` өгсөн. Тоон GPA-ийн оронд `str` классыг дамжуулсан тул энэ нь лабораторийн нуугдсан мужийн алдааг олсон гэсэн үг биш; спецификаци ийм төрлийн оролтод заавал ямар exception өгөхийг заагаагүй.

Энэ багц нуугдсан алдааг илрүүлээгүй. Лабын 40-өөс их, 50-аас хэтрээгүй утгыг зөв гэж хадгалсан assertion энэ үүсгэлтэд байхгүй. Pynguin нь одоогийн хэрэгжилтээс хүлээлт үүсгэдэг тул спецификацитай зөрсөн үр дүнг өөрөө буруу гэж шийдэх oracle байхгүй. Өндөр хамралт нь олон салаа ажилласныг харуулна; шаардлага зөв хэрэгжсэнийг дангаар батлахгүй.

## Эх сурвалж

Багшийн Teams дахь Lab 13 заавар болон `calc.py`-ийн толгойн спецификацийг ашигласан. Хэрэгслийн ажиллуулах нөхцөлийг [Pynguin Quickstart](https://pynguin.readthedocs.io/latest/user/quickstart.html)-аас шалгасан. Багшийн Word файл, starter архивыг репод оруулаагүй.
