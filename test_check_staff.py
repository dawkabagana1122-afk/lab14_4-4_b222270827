"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (
    check_accuracy, check_completeness, check_consistency, check_timeliness,
    check_uniqueness, check_validity, k_anonymity,
)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

def codes(found):
    """[(n, 'U2 ...'), ...] → [(n, 'U2'), ...]"""
    return [(n, why.split()[0]) for n, why in found]


# ------------------------------------------------------------------ Uniqueness (U2)
def test_u2_same_id_other_person_flags_lower_row():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сараа", email="saraa.d@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_same_id_same_person_is_not_u2():
    # Ижил хүн, өөр утас → U2 биш (яг ижил мөр ч биш)
    rows = rows_of(row(), row(ext_phone="5678"))
    assert check_uniqueness(rows) == []


# ------------------------------------------------------------------ Completeness
@pytest.mark.parametrize("value", ["", "   ", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"])
def test_c1_required_placeholder_is_found(value):
    assert codes(check_completeness(rows_of(row(email=value)))) == [(2, "C1")]


def test_c2_optional_placeholder_is_found():
    assert codes(check_completeness(rows_of(row(room="мэдээлэл байхгvй")))) == [(2, "C2")]


def test_c_clean_row_and_empty_optional_are_not_flagged():
    assert check_completeness(rows_of(row(), row(ext_phone="", room=""))) == []


# ------------------------------------------------------------------ Validity
@pytest.mark.parametrize("kw, code", [
    ({"email": "a.b@example.edu; info@example.edu"}, "V2"),
    ({"email": "a.b@example.edu tenhim@example.edu"}, "V2"),
    ({"email": "a.b@@example.edu"}, "V3"),
    ({"email": "a.b@example"}, "V3"),
    ({"email": "a.b@example.edu."}, "V3"),
    ({"ext_phone": "123"}, "V4"),
    ({"room": "30"}, "V5"),
    ({"hire_date": "2019/03/15"}, "V6"),
    ({"hire_date": "2026-13-01"}, "V6"),
    ({"hire_date": "2026-09-02"}, "V7"),
    ({"updated_at": "15.03.2019"}, "V8"),
    ({"staff_id": "S1001"}, "V1"),
])
def test_v_violation_is_found(kw, code):
    assert codes(check_validity(rows_of(row(**kw)))) == [(2, code)]


def test_v_clean_and_boundary_values_are_not_flagged():
    rows = rows_of(row(), row(room="321а", hire_date="2026-09-01"))   # as-of өдөр өөрөө хүчинтэй
    assert check_validity(rows) == []


def test_v_placeholder_is_not_double_counted():
    # Хоосон email-ийг Completeness барина, Validity биш
    assert check_validity(rows_of(row(email=""))) == []


# ------------------------------------------------------------------ Consistency
@pytest.mark.parametrize("kw, code", [
    ({"firstname": "Тэмүүлэн "}, "Co1"),
    ({"lastname": " Сүх"}, "Co1"),
    ({"firstname": "Жaргал"}, "Co2"),          # латин 'a'
    ({"firstname": "Tэмүүлэн"}, "Co2"),        # латин 'T'
    ({"job_title": "Багш нар"}, "Co3"),
    ({"education": "MSc"}, "Co4"),
    ({"education": "магистр"}, "Co4"),
    ({"education": "Магистр "}, "Co4"),
])
def test_co_violation_is_found(kw, code):
    assert codes(check_consistency(rows_of(row(**kw)))) == [(2, code)]


def test_co_clean_row_and_hyphen_name_are_not_flagged():
    assert check_consistency(rows_of(row(), row(lastname="Бат-Эрдэнэ"))) == []


# ------------------------------------------------------------------ Accuracy
def test_a2_unit_name_mismatch_is_found():
    rows = rows_of(row(unit_id="U02", unit_name="Компьютерийн ухааны тэнхим"))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A2")]


def test_a1_unknown_unit_id_is_found():
    assert codes(check_accuracy(rows_of(row(unit_id="U99")), UNITS)) == [(2, "A1")]


def test_a_matching_reference_is_not_flagged():
    assert check_accuracy(rows_of(row()), UNITS) == []


# ------------------------------------------------------------------ Timeliness
def test_t1_one_day_before_boundary_is_stale():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_t1_boundary_day_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


# ------------------------------------------------------------------ k-anonymity
def test_k_anonymity_finds_unique_combination():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"),
                   row(staff_id="S10003", job_title="Профессор", email="p@example.edu"))
    assert k_anonymity(rows) == [4]


def test_k_anonymity_shared_combination_is_not_flagged():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert k_anonymity(rows) == []
