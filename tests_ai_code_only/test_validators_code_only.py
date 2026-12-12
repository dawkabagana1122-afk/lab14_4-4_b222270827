import pytest
import validators


@pytest.mark.parametrize(
    "email, expected",
    [
        ("user@example.com", True),
        ("test@gmail.com", True),
        ("user@test.com", False),
        ("admin@test.com", False),
        ("user@test.com ", True),
        ("userexample.com", False),
        ("", False),
        ("@", True),
        ("user@domain.org", True),
        ("user@sub.test.com", True),
    ],
)
def test_is_valid_email(email, expected):
    assert validators.is_valid_email(email) == expected


@pytest.mark.parametrize(
    "pw, expected",
    [
        ("", "weak"),
        ("a", "weak"),
        ("1234567", "weak"),
        ("abcdefg", "weak"),
        ("12345678", "medium"),
        ("abcdefgh", "medium"),
        ("Abcdefgh", "medium"),
        ("1234567a", "strong"),
        ("abcdefg1", "strong"),
        ("Abc12345", "strong"),
        ("A1", "weak"),
        ("a" * 8, "medium"),
        ("1" * 8, "medium"),
        ("a" * 7 + "1", "strong"),
        ("a" * 100 + "1", "strong"),
    ],
)
def test_password_strength(pw, expected):
    assert validators.password_strength(pw) == expected


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefgh",
        "12345678",
        "a" * 8,
    ],
)
def test_password_strength_boundary_length_8(pw):
    assert validators.password_strength(pw) == "medium"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefg",
        "1234567",
        "a" * 7,
    ],
)
def test_password_strength_boundary_length_7(pw):
    assert validators.password_strength(pw) == "weak"
