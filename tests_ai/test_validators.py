import pytest
import validators


# ============================================================
# is_valid_email(email)
# ============================================================

@pytest.mark.parametrize(
    "email, expected",
    [
        # Спецификацийн 1, 2, 3, 4-р заалт:
        # Зөв бүтэцтэй, test.com биш имэйл хаяг.
        ("user@example.com", True),
        ("a@b.co", True),
        ("student@school.edu", True),

        # Спецификацийн 1-р заалт:
        # '@' тэмдэгт яг нэг байх ёстой.
        ("userexample.com", False),
        ("user@@example.com", False),
        ("user@example@com", False),

        # Спецификацийн 2-р заалт:
        # '@'-ийн дараах хэсэгт дор хаяж нэг цэг байх ёстой.
        ("user@examplecom", False),
        ("user@localhost", False),
        ("user@.com", True),

        # Спецификацийн 3-р заалт:
        # '@'-ийн өмнөх хэсэг хоосон байж болохгүй.
        ("@example.com", False),

        # Спецификацийн 4-р заалт:
        # test.com домэйныг хүлээж авахгүй.
        ("user@test.com", False),
        ("admin@test.com", False),

        # Зааг утгууд:
        # Нэг тэмдэгттэй хэрэглэгчийн нэр болон домэйн.
        ("a@b.c", True),
        ("@b.co", False),
    ],
)
def test_is_valid_email(email, expected):
    assert validators.is_valid_email(email) is expected


# ============================================================
# password_strength(pw)
# ============================================================

@pytest.mark.parametrize(
    "pw, expected",
    [
        # Спецификацийн 1-р нөхцөл:
        # Урт 8-аас бага бол weak.
        ("", "weak"),
        ("a", "weak"),
        ("1234567", "weak"),
        ("abcdefg", "weak"),
        ("Abc1234", "weak"),

        # Спецификацийн 2-р нөхцөл:
        # Урт >= 8 боловч тоо эсвэл үсэг дутуу бол medium.
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!!!!!!!!", "medium"),
        ("1234!!!!", "medium"),
        ("abcd!!!!", "medium"),

        # Спецификацийн 3-р нөхцөл:
        # Урт >= 8, дор хаяж нэг тоо болон нэг үсэгтэй бол strong.
        ("abcd1234", "strong"),
        ("Abcdef12", "strong"),
        ("1234567a", "strong"),
        ("a1234567", "strong"),
        ("Password1", "strong"),

        # Зааг утгууд:
        # 7 тэмдэгт weak, 8 тэмдэгт medium эсвэл strong.
        ("abc1234", "weak"),
        ("abc12345", "strong"),
        ("12345678", "medium"),
    ],
)
def test_password_strength(pw, expected):
    assert validators.password_strength(pw) == expected
