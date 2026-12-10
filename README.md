# Лаборатори 13 — Автомат тест үүсгэлт

Нэр: Ч. Мөнхбаяр  
Оюутны код: B242270045  
Хичээл: F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест

## Орчин

Эцсийн ажиллуулалтыг VirtualBox дахь Ubuntu дээр, Linux-ийн өөрийн `/home/muba/lab13-autogen-linux-20261210` хавтсанд хийсэн. GitHub репог шууд clone хийж, тусдаа `venv` үүсгэсэн. `python3 --version`-ийн бодит гаралт:

```text
Python 3.12.3
```

`python -m pip freeze | grep -iE 'pynguin|hypothesis|pytest|mutmut'`:

```text
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Бүтэн хувилбарууд [results/pip-freeze.txt](results/pip-freeze.txt), орчны мэдээлэл [results/environment.txt](results/environment.txt)-д бий. Ubuntu-д `ensurepip` байгаагүй тул [PyPA virtualenv zipapp](https://bootstrap.pypa.io/virtualenv.pyz)-аар орчноо үүсгэсэн; [гаралт](results/linux-virtualenv.txt), [суулгалт](results/linux-install.txt) нь хадгалагдсан. Эхний Windows хэмжилтүүдийг `results/windows/`-д тусад нь үлдээсэн. `calc.py`, `requirements.txt`, `pyproject.toml`, `covpct.py` нь Starter хувилбар хэвээр.

## A. Pynguin

`PYNGUIN_DANGER_AWARE=1`, `--maximum-search-time 60 --seed 270045 -v` тохиргоогоор Ubuntu дээр ажиллуулсан. [Үүсгэлтийн бүтэн гаралт](results/pynguin-run.txt), тохиргоо ба хайлтын статистик [results/pynguin-search/](results/pynguin-search/)-д бий. 60 секунд нь хайлтын төсөв; дараах assertion үүсгэх шат 230 мутант дээр ажилласан тул нийт хугацаа үүнээс урт болсон. Энэ нь нэмэлт mutmut харьцуулалтын даалгавар биш, Pynguin-ийн өөрийн assertion үүсгэх шат юм.

[Тестийн гаралт](results/pytest-pynguin.txt): **11 passed, 2 xfailed**, нийт 13 тест. [covpct.py-ийн гаралт](results/coverage-pynguin.txt): **Line 33/39 = 84.6%, Branch 24/30 = 80.0%**. pytest-cov-ийн `Cover=83%` нь мөр, салааг нийлүүлсэн үзүүлэлт тул хүснэгтэд түүнийг шууд ашиглаагүй. Эхний Windows ажиллуулалт 23 passed, 1 xfailed, Line 97.4%, Branch 96.7% байсан; [хуучин гаралт](results/windows/pytest-pynguin.txt) тусдаа хадгалагдсан. Python хувилбар, ажиллах хурд, санамсаргүй хайлтын явцаас шалтгаалж үр дүн ялгарсан; энэ хүснэгтэд Ubuntu-гийн багцыг ашиглав.

Үүссэн тестээс уншсан гурван жишээ:

- `test_0`: `gpa({False}) == 0.0` гэж хадгалсан. Жагсаалтын оронд set, тооны оронд `False` ашигласан ч Python үүнийг 0 оноо гэж тооцдог. Энэ нь одоогийн зан төлөвийг тэмдэглэсэн regression assertion.
- `test_3`: truthy string-ийг `has_violation` болгож, гарсан 0-ийг `total_score`-ийн таван аргумент болгосон. Нийлбэр 0 гэж assert хийдэг ч энэ холбоос нь хүний сонгох ойлгомжтой заагийн кейсээс ялгаатай.
- `test_5`: `gpa(b"\x05/") == 0.0` гэж хадгалсан; bytes нь давтахад 5, 47 болж хоёулаа F дүн авдаг. Дараах `gpa([-1, string])` нь эхний сөрөг оноон дээр `ValueError` өгөхийг шалгадаг тул хожуу орсон string-ийн алдаа хүрэгдэхгүй. `var_64` зэрэг нэр нь тестийн зорилгыг өөрөө тайлбарлахгүй.

`test_10`, `test_11`-д Pynguin өөрөө `@pytest.mark.xfail(strict=True)` тавьсан. [Тэмдэглэгээг түр үл тоосон оношилгоо](results/pynguin-linux-xfail-diagnostic.txt)-нд `test_10` нь `gpa(complex(-846.906, 1037.79))` дуудлагаар `calc.py:42` дээр «complex object is not iterable» TypeError өгсөн. `test_11` нь онооны жагсаалтад string оруулж, `calc.py:23` дээр тоотой харьцуулах TypeError өгсөн. Эдгээр нь нуугдсан лабын мужийн алдаа биш; спецификаци ийм төрлийн оролтод заавал ямар exception өгөхийг заагаагүй.

Энэ багц нуугдсан алдааг илрүүлээгүй. Лабын 40-өөс их, 50-аас хэтрээгүй утгыг зөв гэж хадгалсан assertion энэ үүсгэлтэд байхгүй; эх файлыг өөрчлөхгүй дуудлагыг ажигласан [оношилгоонд](results/pynguin-oracle-audit.txt) ийм хүлээн авсан оролт 0 байсан. Pynguin нь одоогийн хэрэгжилтээс хүлээлт үүсгэдэг тул спецификацитай зөрсөн үр дүнг өөрөө буруу гэж шийдэх oracle байхгүй. Хамралт нь ямар салаа ажилласныг харуулна; шаардлага зөв хэрэгжсэнийг дангаар батлахгүй.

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

Дараагийн шатанд яг энэ жишээг `@example(values={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, delta=1)`-ээр тогтоож, зөвхөн `lab-40` параметрт `xfail(strict=True)` нэмсэн. Бусад 9 заагийн гэрээ энгийн ногоон тест хэвээр. Алдаа засагдвал энэ параметр XPASS болж багцыг улаан болгоно; `calc.py`-д засвар хийгээгүй. [Эцсийн гаралт](results/pytest-hypothesis.txt): **27 passed, 1 xfailed**. [Хамралт](results/coverage-hypothesis.txt): **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**. Тогтсон жишээ нь `.hypothesis/` сангүй шинэ clone дээр ч заавал ажиллана.

## C. Хоёр AI-ийн тест

AI 1 нь OpenAI Codex (GPT-6, платформын таних нэр; нарийн snapshot ил гараагүй), AI 2 нь Claude Code 2.1.337-аар дуудсан `claude-opus-5-5`. Хоёуланд нь `calc.py`-г толгойн спецификацитай нь бүтнээр өгсөн. Эхний хүсэлтүүд, хэмжилтийн дараах нэмэлт хүсэлтүүд [prompts/ai1.md](prompts/ai1.md), [prompts/ai2.md](prompts/ai2.md)-д бий. Claude-ийн хоёр хүсэлт тус бүр нэг model turn байсан; файл унших, команд ажиллуулах, бусад agent дуудах хэрэгсэл идэвхгүй байсан.

Давталтын хүсэлтүүдийг Windows-ийн эхний хэмжилтээр өгсөн. Доорх нь ижил baseline болон сайжруулсан AI кодыг Ubuntu дээр дахин ажиллуулсан хэмжилт; тоонууд Windows-ийнхтой ижил гарсан:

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

Доорх нь Ubuntu ажиллуулалтын бодит хэмжилт. AI мөрүүд нь давталтын дараах багц; Line/Branch хувь бүр тухайн JSON-ийн `totals`-оос `covpct.py`-аар гарсан.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? | Нотолгоо |
| --- | ---: | ---: | --- | --- |
| Pynguin | 84.6 | 80.0 | Үгүй | [JSON](results/cov-pynguin.json), [гаралт](results/pytest-pynguin.txt) |
| Hypothesis | 100.0 | 100.0 | Тийм, lab=41 | [JSON](results/cov-hypothesis.json), [улаан гаралт](results/hypothesis-bug.txt) |
| AI 1 — OpenAI Codex | 100.0 | 100.0 | Тийм, lab=41 | [JSON](results/cov-ai1-after.json), [гаралт](results/pytest-ai1-after.txt) |
| AI 2 — Claude Opus 5.5 | 100.0 | 100.0 | Тийм, 40 < lab ≤ 50 | [JSON](results/cov-ai2-after.json), [гаралт](results/pytest-ai2-after.txt) |

## Дүгнэлт

Pynguin олон төрлийн оролтоор салаануудыг хурдан ажиллуулж, одоогийн зан төлөвийн regression багц үүсгэсэн. Гэхдээ өөрийн ажигласан үр дүнг oracle болгосон тул лабын зөв дээд хязгаарыг тогтоож чадаагүй. Hypothesis-д талбар бүрийн алдааны гэрээг тусгаарлаж өгснөөр лабын 41 гэсэн жижиг сөрөг жишээ олдсон. Зөвхөн гаралтын мужийг шалгасан шинж нь ийм буруу оролтыг буцаасан 41-ийг зөвшөөрөх байв. Хоёр AI спецификациас хүлээлт гаргаж алдааг барьсан ч тэдний тестийг бодитоор ажиллуулж, oracle-той тулгах шаардлага хэвээр байлаа. Claude-ийн давталтаар хамралт өсөөгүй боловч хөвөгч цэгийн нарийн зааг, метаморф хамаарал нэмэгдсэн. Лаб 9-ийн хамралт, Лаб 11-ийн mutation testing-тэй холбовол ажилласан мөрийн тоо нь assertion буруу хэрэгжилтийг ялгах чадвартай адил хэмжүүр биш. Тооцооллын дүрэмтэй модульд Hypothesis-ийн гэрээ, AI-ийн заагийн тест, Pynguin-ийн regression тестийг хослуулан хэрэглэх нь тохиромжтой. strict xfail ба тогтсон сөрөг жишээ нь мэдэгдсэн алдааг нуухгүй хадгалж, хэрэгжилт засагдвал хүлээлтийг дахин хянах дохио өгдөг.

## Дахин ажиллуулах

Python 3.11+ орчинд репогийн root хавтсаас:

```bash
curl -o /tmp/lab13-virtualenv.pyz https://bootstrap.pypa.io/virtualenv.pyz
python3 /tmp/lab13-virtualenv.pyz venv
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

Эцсийн Ubuntu багцтай `6918381` commit-ийг GitHub-аас дахин шинэ `/home/muba/lab13-fresh-clone-20261210` хавтсанд clone хийсэн. Шинэ venv-д шаардлагуудыг [дахин суулгаад](results/fresh-clone-linux-install.txt) бүх тестийг default discovery-оор ажиллуулсан. [Бодит гаралт](results/fresh-clone-linux.txt): **329 passed, 13 xfailed**, нийт 342 тест; [хамралт](results/cov-fresh-clone-linux.json) нь **Line 39/39 = 100.0%, Branch 30/30 = 100.0%**. Starter-тай харьцуулсан `calc.py`, `requirements.txt`, `pyproject.toml`, `covpct.py`-ийн diff бүгд хоосон. Windows-оос тестийн тоо ялгарсан нь Pynguin-ийн Ubuntu дээр шинээр үүсгэсэн багц 13 тесттэй болсонтой холбоотой; бусад багцын тоо өөрчлөгдөөгүй.

## Эх сурвалж

Багшийн Teams дахь Lab 13 заавар болон `calc.py`-ийн толгойн спецификацийг ашигласан. Хэрэгслийн ажиллуулах нөхцөлийг [Pynguin Quickstart](https://pynguin.readthedocs.io/latest/user/quickstart.html)-аас шалгасан. Багшийн Word файл, starter архивыг репод оруулаагүй.
