# Ажил 2 — Код → нэгжийн тест

## Prompt A — бүтэн файл (спецификаци + код)

- **AI:** ChatGPT (OpenAI), загвар **GPT-6**
- **Огноо:** 2026-12-12
- **Орчин:** шинэ чат (Prompt B-гийн чатаас тусдаа)
- **Хадгалсан:** `tests_ai/test_validators.py` (AI-ийн гаралтыг засваргүй, commit «Ажил 2a»)

````
Доорх Python модульд pytest тестүүд бич (parametrize ашигла, зааг утгуудыг оруулаарай).
Модулийн толгой дахь docstring нь СПЕЦИФИКАЦИ. Хэрэв код спецификациас зөрвөл тестийг
СПЕЦИФИКАЦИЙН дагуу бич — кодын одоогийн үр дүнд тааруулж бичиж болохгүй.
Хүлээгдэх утга бүрийг спецификацийн аль заалтаас гаргасныг коммент болгож бич.
Модулийг `import validators` гэж import хий. Зөвхөн нэг бүтэн тест файл буцаа.

"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
````

### AI-ийн гаралтын гол хэсэг

Тест бүрийн өмнө спецификацийн заалтыг коммент болгож бичсэн, хүлээгдэх утгыг спецификациас гаргасан:

```python
# Спецификацийн 1-р заалт: '@' тэмдэгт яг нэг байх ёстой.
("user@@example.com", False),
# Спецификацийн 2-р заалт: '@'-ийн дараах хэсэгт дор хаяж нэг цэг байх ёстой.
("user@localhost", False),
("user@.com", True),
# Спецификацийн 3-р заалт: '@'-ийн өмнөх хэсэг хоосон байж болохгүй.
("@example.com", False),
```

Бүтэн гаралт: `tests_ai/test_validators.py` (32 тест). Анхны код дээр: **6 failed, 26 passed** — `results/pytest-ai-before.txt`.

## Prompt B — зөвхөн код (docstring-гүй)

- **AI:** ChatGPT (OpenAI), загвар **GPT-6**
- **Огноо:** 2026-12-12
- **Орчин:** шинэ чат (Prompt A-гийн чатаас тусдаа, спецификацийг хараагүй)
- **Хадгалсан:** `tests_ai_code_only/test_validators_code_only.py` (AI-ийн гаралтыг засваргүй)

````
Доорх Python модульд pytest тестүүд бич (parametrize ашигла, зааг утгуудыг оруулаарай).
Модулийг `import validators` гэж import хий. Зөвхөн нэг бүтэн тест файл буцаа.

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```
````

### AI-ийн гаралтын гол хэсэг

AI кодын үйлдлийг «зөв» гэж үзэж хүлээгдэх утгыг кодоос гаргасан. Жишээ нь:

```python
("@", True),                 # '@'-ийн өмнө ч, дараа ч юу ч алга — кодын үр дүнг хуулсан
("user@test.com ", True),    # хоосон зайтай test.com — endswith-ийн цоорхойг "зөв" гэж баталгаажуулсан
("user@sub.test.com", True),
```

Бүтэн гаралт: `tests_ai_code_only/test_validators_code_only.py`. Үр дүн (анхны код дээр): **31 passed** — `results/pytest-ai-code-only.txt`.
