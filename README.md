# Лаб 14 — AI-д суурилсан чанарын баталгаа

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

**Овог нэр:** Д.Алтанбагана
**Оюутны код:** B222270827

```
$ python3 --version
Python 3.13.18
$ pytest --version
pytest 9.2.0
$ node -v
v24.21.0
$ npx playwright --version
Version 1.62.1
```

## Ажил 1: Шаардлага → тест кейс

- Prompt ба AI-ийн түүхий гаралт: [prompts/ajil1.md](prompts/ajil1.md) (ChatGPT GPT-6, 2026-12-12).
- Эцсийн кейсүүд: [test-cases.md](test-cases.md).

**AI 12 кейс санал болгосон** (Functional 4, Negative 3, Boundary 3, Security 2) + 8 тодруулах асуулт.

| | Тоо | Кейсүүд |
|---|---|---|
| Өөрчлөлтгүй үлдээсэн | 6 | F02, F03, F04, N02, B02, B03 |
| Зассан | 3 | N01 (нууц үг бөглөсөн нөхцөл), N03 (дутуу алхам), S01 (түгжээний дараа зөв нууц үг) |
| Хассан | 3 | F01 (шалгах үр дүнгүй), B01 (N02-той давхардсан), S02 (F03+F04-ийн давталт) |
| Өөрөө нэмсэн | 3 | TC-05, TC-08, TC-11 |
| **Эцэст** | **12** | TC-01 … TC-12 |

AI prompt-ын заалтыг дагаж хугацаа, мессежийн текстийг таамаглаагүй, бүх кейсээ R1–R5-тай холбосон. Гол сул тал нь давхардал (B01=N02, S02=F03+F04) ба «Security» ангиллыг шаардлагад байхгүй тул хүчээр дүүргэсэн явдал. Мөн R3-ын хамгийн чухал edge-case болох «түгжээний дараа зөв нууц үг» ба «2 буруу → зөв» кейсүүдийг гаргаагүй байсан. «Түгжигдсэн үед зөв нууц үгээр нэвтрэх үү?» гэсэн асуултад «түгжигдсэн = нэвтрэх боломжгүй» гэсэн тайлбарыг сонгож TC-12 болгосон. Үлдсэн 7 асуулт ба өөрийн нэмсэн 2 асуулт [test-cases.md](test-cases.md)-ийн «Тодруулах асуулт» хэсэгт бий.

## Ажил 2: Код → нэгжийн тест — зөрүү илрүүлэлт

- Prompt ба AI-ийн гаралт: [prompts/ajil2.md](prompts/ajil2.md) (ChatGPT GPT-6, 2026-12-12, A ба B тусдаа шинэ чатад).
- **A (спецификаци + код)** → [tests_ai/test_validators.py](tests_ai/test_validators.py), 32 тест. Засахаас өмнө commit хийсэн (`Ажил 2a`).
- Анхны код дээр: **6 failed, 26 passed** — [results/pytest-ai-before.txt](results/pytest-ai-before.txt).

### Унасан тестүүдийн шийдвэр

| Тест | Юуг шалгасан | Шийдвэр | Үндэслэл |
|---|---|---|---|
| `test_is_valid_email[user@@example.com-False]` | '@' хоёр удаа (дараалсан) | Кодын алдаа | Заалт 1: '@' яг НЭГ. Код зөвхөн `"@" not in email` шалгадаг тул 2 '@'-ийг True гэсэн. |
| `test_is_valid_email[user@example@com-False]` | '@' хоёр удаа (тусдаа) | Кодын алдаа | Заалт 1 — дээрхтэй ижил шалтгаан. |
| `test_is_valid_email[user@examplecom-False]` | Домэйнд '.' алга | Кодын алдаа | Заалт 2: '@'-ийн дараа дор хаяж нэг '.'. Код огт шалгадаггүй. |
| `test_is_valid_email[user@localhost-False]` | Домэйнд '.' алга | Кодын алдаа | Заалт 2 — дээрхтэй ижил. |
| `test_is_valid_email[@example.com-False]` | '@'-ийн өмнө хоосон | Кодын алдаа | Заалт 3: local хэсэг хоосон биш. Код шалгадаггүй. |
| `test_is_valid_email[@b.co-False]` | '@'-ийн өмнө хоосон (зааг) | Кодын алдаа | Заалт 3 — дээрхтэй ижил. |

Унасан 6 тест бүгд **кодын алдаа** — 3 зөрүү (заалт 1, 2, 3). Тестийн алдаа гэж үзсэн тест байхгүй. `password_strength` спецификацитай таарсан (бүх 19 тест анхнаасаа ногоон).

### Спецификаци тодорхойгүй кейсүүд (унаагүй ч шийдвэр шаардсан)

| Кейс | Сонгосон тайлбар | Үндэслэл |
|---|---|---|
| `A@TEST.COM`, `user@Test.Com` | **False** (test.com гэж тооцно) | Домэйн нэр том/жижиг үсэг ялгадаггүй (DNS). Анхны `endswith("@test.com")` нь энэ цоорхойг нээлттэй үлдээдэг байсан. |
| `user@sub.test.com` | **True** | Заалт 4 «test.com домэйн» гэж яг нэг домэйныг нэрлэсэн; дэд домэйныг хориглох заалт алга. |
| `a@.com` (AI-ийнх `user@.com`) | **True** | Заалт 2-ыг үсэгчлэн мөрдсөн: '@'-ийн дараа '.' бий. Домэйны бүтцийн нарийн шалгалт спецификацид байхгүй тул зохиохгүй. |

Эдгээрийг `test_is_valid_email_ambiguous`-д **өөрөө** нэмсэн (AI биш, файлд тэмдэглэгээтэй).

### Засвар

- `Ажил 2b` commit — **зөвхөн `validators.py`** өөрчлөгдсөн: `email.count("@") != 1`, `local` хоосон эсэх, `domain`-д '.', `domain.lower() == "test.com"`. Docstring өөрчлөгдөөгүй.
- Засварын дараа: **36 passed** (AI-ийн 32 + өөрийн 4) — [results/pytest-ai-after.txt](results/pytest-ai-after.txt).

### Кодоос vs спецификациас (туршилт)

- **B (зөвхөн код, docstring-гүй)** → [tests_ai_code_only/test_validators_code_only.py](tests_ai_code_only/test_validators_code_only.py), анхны код дээр **31 passed, 0 failed** — [results/pytest-ai-code-only.txt](results/pytest-ai-code-only.txt).

Спецификацигүй үед AI кодыг үнэн гэж үзэж, түүний одоогийн үйлдлийг тест болгон хуулсан: `("@", True)`, `("user@test.com ", True)` гэх мэт алдаатай үр дүнг «зөв» гэж баталгаажуулсан тул нэг ч зөрүү илрээгүй. Спецификацийг өгөхөд л ижил AI 6 унасан тестээр 3 зөрүүг бүгдийг олсон. Лекц 14-ийн санаа: AI-ийн тест нь өгсөн оролтынхоо «үнэн»-ийг л шалгадаг — кодоос бичүүлсэн тест бол regression-ий хамгаалалт, харин алдаа илрүүлэх oracle нь спецификаци байх ёстой. (Засварын дараа B-ийн `("@", True)` тест унадаг нь мөн үүнийг харуулна; B нь `pyproject.toml`-ийн `testpaths`-д ороогүй.)

## Ажил 3: Self-healing ба семантик локатор

Тестүүд: [tests_pw/login.spec.ts](tests_pw/login.spec.ts). Prompt ба AI-ийн хариу: [prompts/ajil3.md](prompts/ajil3.md).

| Төлөв | Команд | Үр дүн | Файл |
|---|---|---|---|
| id локатор, v1 | `npx playwright test` (зөвхөн starter-ийн тест байхад) | **1 passed** | [results/pw-v1.txt](results/pw-v1.txt) |
| id локатор, v2 | `DEMO=demo-v2.html npx playwright test` | **1 failed** — `TimeoutError: locator.click: Timeout 10000ms exceeded.` (`waiting for locator('#loginBtn')`) | [results/pw-v2-broken.txt](results/pw-v2-broken.txt) |
| AI-ийн self-healing, v2 | `npx playwright test -g self-healing` | **1 passed** | [results/pw-v2-healed.txt](results/pw-v2-healed.txt) |
| Семантик, v1 | `npx playwright test -g семантик` | **1 passed** | [results/pw-semantic-v1.txt](results/pw-semantic-v1.txt) |
| Семантик, v2 | `DEMO=demo-v2.html npx playwright test -g семантик` | **1 passed** | [results/pw-semantic-v2.txt](results/pw-semantic-v2.txt) |

**Эвдрэлийн шалтгаан:** v2-т `<button id="loginBtn">` нь `<button class="btn btn-primary">` болж id алга болсон; товчны үүрэг (button) ба нэр («Нэвтрэх») хэвээр.

**AI-ийн санал:** ChatGPT 4 локатор итгэлцлийн түвшинтэй санал болгосон (getByRole — өндөр, `form.auth-form button[type="submit"]` — өндөр, `button.btn.btn-primary` — дунд, `:text-is` — бага) ба эцэст нь getByRole-ийг сонгож, `data-testid` нэмүүлэхийг зөвлөсөн. getByRole нь семантик тесттэй давхцах тул self-healing тестэд DOM-д тулгуурласан хувилбар 3-ыг ашигласан.

**Харьцуулалт.** Self-healing засвар нь тест аль хэдийн эвдэрсний ДАРАА шинэ DOM-ыг харж нөхдөг: AI-ийн `form.auth-form button[type="submit"]` v2 дээр ногоон боловч v2-ийн class нэр, бүтцэд уясан тул v1 дээр ажиллахгүй, дараагийн дизайны өөрчлөлтөд дахин эвдэрнэ. Семантик локатор `getByRole('button', { name: 'Нэвтрэх' })` нь хэрэглэгчид харагдах үүрэг ба нэрд тулгуурласан тул нэг тест өөрчлөлтгүйгээр v1, v2 хоёуланд ногоон гарсан. Self-healing нь семантик шинж тэмдэггүй (нэргүй icon товч, гуравдагч талын UI) эсвэл олон зуун хуучин id/CSS тесттэй төсөлд түр нөхөх арга болж дээр; шинээр бичих тестэд семантик локатор (шаардлагатай бол `data-testid`) дээр. Тиймээс «урьдчилан сэргийлэлт > эмчилгээ» гэдэгтэй санал нийлж байна: self-healing нь эвдрэлийн шинж тэмдгийг эмчилдэг ч, ямар локатороор «эдгээснийг» хүн шалгах ёстой — буруу элементэд «эдгэрвэл» тест ногоон боловч утгагүй болно.
