# Ажил 3 — Self-healing локатор

- **AI:** ChatGPT (OpenAI), загвар **GPT-6**
- **Огноо:** 2026-12-12
- **Орчин:** шинэ чат
- **Оролт:** эвдрэлийн мессеж (`results/pw-v2-broken.txt`-ээс) + `demo-v2.html`-ийн бүтэн DOM

## Prompt

````
Миний Playwright тест хуучин хуудсан дээр `page.locator('#loginBtn').click()` гэж нэвтрэх товчийг дарж байсан.
Хуудас шинэчлэгдсэний дараа тест ингэж унаж байна:

TimeoutError: locator.click: Timeout 10000ms exceeded.
Call log:
  - waiting for locator('#loginBtn')

Шинэ хуудасны DOM:

<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>

Эвдэрсэн `#loginBtn` локаторын оронд шинэ локатор санал болго (self-healing).
Хэд хэдэн хувилбар өгч, тус бүрд нь итгэлцлийн түвшин (өндөр/дунд/бага) болон
үндэслэлээ тайлбарла: DOM дахь ямар шинж тэмдэг дээр тулгуурласан, ирээдүйд
дахин эвдрэх эрсдэл юу вэ. Эцэст нь аль нэгийг нь сонгож, Playwright TypeScript
кодын нэг мөрөөр өг.
````

## AI-ийн хариултын гол хэсэг

| # | Локатор | AI-ийн итгэлцэл | AI-ийн хэлсэн эрсдэл |
|---|---|---|---|
| 1 | `page.getByRole('button', { name: 'Нэвтрэх' })` | Өндөр | Текст өөрчлөгдөх, хэл солигдох, ижил нэртэй товч |
| 2 | `page.locator('button.btn.btn-primary')` | Дунд | Дизайн шинэчлэгдэхэд class өөрчлөгдөх |
| 3 | `page.locator('form.auth-form button[type="submit"]')` | Өндөр | Form class эсвэл бүтэц өөрчлөгдөх |
| 4 | `page.locator('button:text-is("Нэвтрэх")')` | Бага | Текст давхцах |

> «Санал болгож буй хувилбар — Хувилбар 1 — getByRole() … Хэрэглэгчийн харж буй товчны нэр дээр үндэслэнэ. CSS class болон ID-ийн өөрчлөлтөөс хамаарахгүй.»
> «Боломжтой бол хөгжүүлэгчээс товчинд data-testid="login-button" нэмүүлэх нь … тогтвортой тест бичихэд тусална.»

## Миний шийдвэр

AI-ийн эцсийн сонголт (1) нь даалгаврын «семантик локатор»-той яг ижил тул self-healing тестэд AI-ийн **DOM-д тулгуурласан** «Өндөр» итгэлцэлтэй хувилбар **3**-ыг авсан — ингэснээр «DOM-оос нөхөж засах» ба «урьдчилан семантик бичих» хоёрыг тусад нь харьцуулах боломжтой. Тест: `tests_pw/login.spec.ts` → `self-healing локатор (AI) — demo-v2.html`.
