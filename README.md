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

## B. Hypothesis

`test_properties.py` нь 16 property/гэрээний функцтэй, параметрүүдийг задлахад 28 тест болно. Муж/инвариант, гаралтын олонлог, алдааны гэрээ, метаморф хамаарал, монотон чанар гэсэн 5 төрөл ашигласан. Жишээ нь голчийг жагсаалтыг давтаад өөрчлөгдөхгүй гэж, тэтгэлгийг GPA өсөхөд буурахгүй гэж шалгана. Тоон стратегиуд төгсгөлөг утгууд үүсгэнэ.

`total_score`-ийн 5 талбар бүрд доод болон дээд заагийн гаднах утгыг тусад нь үүсгэнэ. Зөвхөн нэг талбарыг хүчингүй болгож, үлдсэн дөрвийг хүчинтэй мужид байлгана. Ингэснээр өөр талбарын exception нь шалгаж буй гэрээний алдааг халхлахгүй. Алдаатай утга доод талд `-1..-100`, дээд талд `cap+1..cap+100` байна.

[Эхний улаан гаралт](results/hypothesis-bug.txt): **1 failed, 27 passed**. Hypothesis дараах хамгийн жижиг жишээ рүү хумисан:

```text
field='lab', cap=40
values={'att': 0, 'lab': 0, 'quiz1': 0, 'quiz2': 0, 'exam': 0}
delta=1
```

Тест `lab`-ыг `cap + delta` болгосны дараах бодит дуудлага нь `total_score(0, 41, 0, 0, 0)`. Спецификациар лаб 0–40 тул `ValueError` гарах ёстой ч 41 буцаадаг. Иймээс буцаах утгыг зөвхөн 0–100 эсэхээр шалгасан property энэ жишээг барихгүй. Улаан гаралт үүссэн үеийн тестүүд тусдаа commit-д хадгалагдсан.

Дараагийн шатанд яг энэ жишээг `@example(values={...бүх талбар 0...}, delta=1)`-ээр тогтоож, зөвхөн `lab-40` параметрт `xfail(strict=True)` нэмсэн. Бусад 9 заагийн гэрээ энгийн ногоон тест хэвээр. Алдаа засагдвал энэ параметр XPASS болж багцыг улаан болгоно; `calc.py`-д засвар хийгээгүй. [Эцсийн гаралт](results/pytest-hypothesis.txt): **27 passed, 1 xfailed**. [Хамралт](results/coverage-hypothesis.txt): **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**. Тогтсон жишээ нь `.hypothesis/` сангүй шинэ clone дээр ч заавал ажиллана.

## C. Хоёр AI-ийн тест

AI 1 нь OpenAI Codex (GPT-6, платформын таних нэр; нарийн snapshot ил гараагүй), AI 2 нь Claude Code 2.1.337-аар дуудсан `claude-opus-5-5`. Хоёуланд нь `calc.py`-г толгойн спецификацитай нь бүтнээр өгсөн. Эхний хүсэлтүүд, хэмжилтийн дараах нэмэлт хүсэлтүүд [prompts/ai1.md](prompts/ai1.md), [prompts/ai2.md](prompts/ai2.md)-д бий. Claude-ийн хоёр хүсэлт тус бүр нэг model turn байсан; файл унших, команд ажиллуулах, бусад agent дуудах хэрэгсэл идэвхгүй байсан.

Windows дахь эхний хэмжилтүүд:

| AI | Өмнөх тестийн гаралт | Өмнөх Line / Branch | Дараах тестийн гаралт | Дараах Line / Branch |
| --- | --- | --- | --- | --- |
| Codex | 38 passed, 1 failed | 94.9% / 93.3% | 40 passed, 1 xfailed | 100.0% / 100.0% |
| Claude Opus 5.5 | 168 passed, 7 failed | 100.0% / 100.0% | 251 passed, 9 xfailed | 100.0% / 100.0% |

Codex-ийн `Missing` баганад 41, 56 байсан: хоосон GPA жагсаалтын exception ба тэтгэлэггүй эцсийн буцаалт. Эдгээрт хоёр тест нэмээд хамралтыг дахин хэмжсэн. Claude эхний удаад бүх мөр, салааг ажиллуулсан тул дутуу мөр байгаагүй. Нэмэлт хүсэлтээр `math.nextafter` ашигласан заагийн тест, GPA-ийн метаморф хамаарал, сул инвариантыг нөхөх алдааны гэрээ нэмүүлсэн; хамралт 100% хэвээр, харин шалгасан хүлээлтүүд нэмэгдсэн. Бүх өмнө/дараах JSON болон pytest, `covpct.py`-ийн текст гаралт `results/`-д тусдаа бий.

### Улаан тестүүдийн ангилал

Дараах мөрүүд нь эхний хувилбаруудын тестийн мөрийг заана: Codex baseline commit `5dce778`, Claude baseline commit `9d6a4ad`. Бүгдийн үндсэн шалтгаан нь `calc.py:62` дахь `lab > 50` шалгалт; oracle нь `lab > 40`-д `ValueError` шаарддаг.

| Тест | Алдааны мөр / шинж | Аль нь буруу | Хийсэн үйлдэл |
| --- | --- | --- | --- |
| Codex `test_total_score_invalid[1-41]` | test_calc.py:58, ValueError гараагүй | Код | Тухайн параметрийг strict xfail болгож хадгалсан |
| Claude `test_total_score_lab_out_of_range_raises[40.01]` | test_calc.py:231, ValueError гараагүй | Код | Тухайн параметрийг strict xfail болгосон |
| Claude `test_total_score_lab_out_of_range_raises[41]` | test_calc.py:231, ValueError гараагүй | Код | Тухайн параметрийг strict xfail болгосон |
| Claude `test_total_score_lab_out_of_range_raises[45]` | test_calc.py:231, ValueError гараагүй | Код | Тухайн параметрийг strict xfail болгосон |
| Claude `test_total_score_lab_out_of_range_raises[50]` | test_calc.py:231, ValueError гараагүй | Код | Тухайн параметрийг strict xfail болгосон |
| Claude `test_total_score_never_returns_above_100[10-50-10-10-30]` | test_calc.py:268, 110 буцаасан | Код | Assert-ийг хэвээр хадгалж strict xfail болгосон |
| Claude `test_total_score_never_returns_above_100[10-45-10-10-30]` | test_calc.py:268, 105 буцаасан | Код | Assert-ийг хэвээр хадгалж strict xfail болгосон |
| Claude `test_total_score_never_returns_above_100[10-40.5-10-10-30]` | test_calc.py:268, 100.5 буцаасан | Код | Assert-ийг хэвээр хадгалж strict xfail болгосон |

Эхний улаан тестүүдээс AI-ийн хүлээлт спекийг зөрчсөн жишээ гараагүй тул hallucination гэж зохиомлоор бүртгээгүй. Claude-ийн эхний `total_score(0, 50, 0, 0, 0)`-ийн зөвхөн 0–100 инвариант шалгасан кейс ногоон байсан ч алдааны гэрээг бүрэн шалгаагүй. Давталтаар үүнд заавал `ValueError` шаардах тогтсон тест, мөн `math.nextafter(40.0, inf)`-ийн тест нэмсэн; эдгээр хоёр шинэ кейс мөн strict xfail. Эхний тестүүдээс нэгийг ч устгаагүй, exception хүлээлтийг сулруулаагүй; давхардсан тайлбар комментуудыг цөөлсөн.

Хоёр AI хоёулаа нуугдсан алдааг илрүүлсэн. Спецификаци өгсөн учраас 40 гэсэн зөв дээд хязгаарыг хэрэгжилтийн 50-тай харьцуулсан хүлээлт гаргах боломжтой байв. Зөвхөн хэрэгжилтийг дуурайж тест бичвэл 41–50-г зөв гэж баталгаажуулж болох юм. AI-ийн гаралтыг шууд зөв гэж үзээгүй: тооцоолол, exception-ийн гэрээ бүрийг oracle болон бодит pytest гаралттай тулгасан.

## Харьцуулалт

Доорх нь эхний Windows ажиллуулалтын бодит хэмжилт. AI мөрүүд нь давталтын дараах багц; Line/Branch хувь бүр тухайн JSON-ийн `totals`-оос `covpct.py`-аар гарсан.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? | Нотолгоо |
| --- | ---: | ---: | --- | --- |
| Pynguin | 97.4 | 96.7 | Үгүй | [JSON](results/windows/cov-pynguin.json), [гаралт](results/windows/pytest-pynguin.txt) |
| Hypothesis | 100.0 | 100.0 | Тийм, lab=41 | [JSON](results/windows/cov-hypothesis.json), [улаан гаралт](results/windows/hypothesis-bug.txt) |
| AI 1 — OpenAI Codex | 100.0 | 100.0 | Тийм, lab=41 | [JSON](results/windows/cov-ai1-after.json), [гаралт](results/windows/pytest-ai1-after.txt) |
| AI 2 — Claude Opus 5.5 | 100.0 | 100.0 | Тийм, 40 < lab ≤ 50 | [JSON](results/windows/cov-ai2-after.json), [гаралт](results/windows/pytest-ai2-after.txt) |

## Дүгнэлт

Pynguin олон төрлийн оролтоор салаануудыг хурдан ажиллуулж, одоогийн зан төлөвийн regression багц үүсгэсэн. Гэхдээ өөрийн ажигласан үр дүнг oracle болгосон тул лабын зөв дээд хязгаарыг тогтоож чадаагүй. Hypothesis-д талбар бүрийн алдааны гэрээг тусгаарлаж өгснөөр лабын 41 гэсэн жижиг сөрөг жишээ олдсон. Зөвхөн гаралтын мужийг шалгасан шинж нь ийм буруу оролтыг буцаасан 41-ийг зөвшөөрөх байв. Хоёр AI спецификациас хүлээлт гаргаж алдааг барьсан ч тэдний тестийг бодитоор ажиллуулж, oracle-той тулгах шаардлага хэвээр байлаа. Claude-ийн давталтаар хамралт өсөөгүй боловч хөвөгч цэгийн нарийн зааг, метаморф хамаарал нэмэгдсэн. Лаб 9-ийн хамралт, Лаб 11-ийн mutation testing-тэй холбовол ажилласан мөрийн тоо нь assertion буруу хэрэгжилтийг ялгах чадвартай адил хэмжүүр биш. Тооцооллын дүрэмтэй модульд Hypothesis-ийн гэрээ, AI-ийн заагийн тест, Pynguin-ийн regression тестийг хослуулан хэрэглэх нь тохиромжтой. strict xfail ба тогтсон сөрөг жишээ нь мэдэгдсэн алдааг нуухгүй хадгалж, хэрэгжилт засагдвал хүлээлтийг дахин хянах дохио өгдөг.

## Дахин ажиллуулах

Python 3.11+ орчинд репогийн root хавтсаас:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
```

Багцын хамралтыг тусад нь хэмжих жишээ:

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-hypothesis.json
python covpct.py results/cov-hypothesis.json
```

`calc.py`-г өөрчлөлгүй үлдээснийг `git diff Starter HEAD -- calc.py`-аар шалгаж болно (`Starter` tag нь `e6fce1c` анхны commit). Эхний улаан багцууд, дараах strict xfail тэмдэглэгээ, хоёр AI-ийн baseline ба давталтууд тус тусын бодит commit-д бий. Тест, тайланг AI-ийн тусламжтай бэлтгэж, бүх дурдсан үр дүнг хадгалсан командын гаралтаар шалгасан.

GitHub дахь `bb1fca7` commit-ийг шинэ хавтсанд clone хийж, шинэ `venv`-д шаардлагуудыг суулгаад энгийн `pytest` discovery ажиллуулсан. [Шинэ clone-ийн гаралт](results/fresh-clone-windows.txt): **341 passed, 12 xfailed**, нийт 353 тест; [хамралт](results/cov-fresh-clone-windows.json) нь **Line 39/39, Branch 30/30**. `calc.py`-ийн Starter-тай хийсэн diff хоосон. Шинэ clone-д `.hypothesis/` сан, өмнөх venv байгаагүй.

## Эх сурвалж

Багшийн Teams дахь Lab 13 заавар болон `calc.py`-ийн толгойн спецификацийг ашигласан. Хэрэгслийн ажиллуулах нөхцөлийг [Pynguin Quickstart](https://pynguin.readthedocs.io/latest/user/quickstart.html)-аас шалгасан. Багшийн Word файл, starter архивыг репод оруулаагүй.
