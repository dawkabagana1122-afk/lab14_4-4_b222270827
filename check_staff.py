#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """Жишээ болгож U1-ийг бичиж өгсөн. U2-ийг (staff_id зөрчил) ТА нэм."""
    found = []
    seen = set()
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
    # U2: нэг staff_id өөр овог/нэртэй хүнд олгогдсон бол доод мөр нь зөрчил
    first_name_of = {}   # {staff_id: (овог, нэр)} — тухайн ID анх гарсан мөрийнх
    for n, r in rows:
        sid = r["staff_id"].strip()
        person = (r["lastname"].strip(), r["firstname"].strip())
        if sid in first_name_of and first_name_of[sid] != person:
            found.append((n, f"U2 {sid} өөр хүнд давхар олгогдсон"))
        first_name_of.setdefault(sid, person)
    return found


# ------------------------------------------------------------------ Completeness
def is_placeholder(value):
    """Хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй' (латин v-тэй ч) → True."""
    s = value.strip().lower().replace("v", "ү")   # латин v → кирилл ү
    return s in ("", "-", "0", "мэдээлэл байхгүй")


def check_completeness(rows):
    required = ["staff_id", "lastname", "firstname", "unit_id", "unit_name",
                "job_title", "education", "email", "hire_date", "updated_at"]
    optional = ["ext_phone", "room"]
    found = []
    for n, r in rows:
        for col in required:
            if is_placeholder(r[col]):
                found.append((n, f"C1 {col} хоосон/орлуулагч: {r[col]!r}"))
        for col in optional:
            if r[col] != "" and is_placeholder(r[col]):
                found.append((n, f"C2 {col} орлуулагч утга: {r[col]!r}"))
    return found


# ------------------------------------------------------------------ Validity
EMAIL_RE = re.compile(r"[^@\s,;]+@[^@\s,;]+\.[^@\s,;.]+")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def parse_date(text):
    """'YYYY-MM-DD' бөгөөд бодит огноо бол date, үгүй бол None."""
    if not DATE_RE.fullmatch(text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:          # ж: 2026-13-01
        return None


def check_validity(rows):
    # Формат шалгалтыг зөвхөн утга байгаа үед (орлуулагч биш) хийнэ — Completeness-тэй давхардуулахгүй
    found = []
    for n, r in rows:
        sid = r["staff_id"]
        if not is_placeholder(sid) and not re.fullmatch(r"S\d{5}", sid):
            found.append((n, f"V1 staff_id формат буруу: {sid!r}"))

        email = r["email"]
        if not is_placeholder(email):
            if email.count("@") >= 2 and re.search(r"[;,\s]", email.strip()):
                found.append((n, f"V2 нэг нүдэнд олон email: {email!r}"))
            elif not EMAIL_RE.fullmatch(email):
                found.append((n, f"V3 email формат буруу: {email!r}"))

        phone = r["ext_phone"]
        if phone != "" and not is_placeholder(phone) and not re.fullmatch(r"\d{4}", phone):
            found.append((n, f"V4 ext_phone 4 орон биш: {phone!r}"))

        room = r["room"]
        if room != "" and not is_placeholder(room) and not re.fullmatch(r"\d{3}[а-яөү]?", room):
            found.append((n, f"V5 room формат буруу: {room!r}"))

        hire = r["hire_date"]
        if not is_placeholder(hire):
            d = parse_date(hire)
            if d is None:
                found.append((n, f"V6 hire_date формат буруу: {hire!r}"))
            elif d > AS_OF:
                found.append((n, f"V7 hire_date as-of-оос хойш: {hire}"))

        upd = r["updated_at"]
        if not is_placeholder(upd) and parse_date(upd) is None:
            found.append((n, f"V8 updated_at формат буруу: {upd!r}"))
    return found


# ------------------------------------------------------------------ Consistency
JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
              "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
              "Инженер", "Менежер"}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
CYR = "А-Яа-яЁёӨөҮү"


def check_consistency(rows):
    found = []
    for n, r in rows:
        for col in ("lastname", "firstname"):
            v = r[col]
            if is_placeholder(v):
                continue
            if v != v.strip() or "  " in v:
                found.append((n, f"Co1 {col} илүү зайтай: {v!r}"))
            if not re.fullmatch(rf"[{CYR}]+(-[{CYR}]+)*", v.strip()):
                bad = "".join(sorted({ch for ch in v.strip() if not re.match(rf"[{CYR}-]", ch)}))
                found.append((n, f"Co2 {col} кирилл бус тэмдэгт ({bad!r}): {v!r}"))
        job = r["job_title"]
        if not is_placeholder(job) and job not in JOB_TITLES:
            found.append((n, f"Co3 job_title жагсаалтаас гадуур: {job!r}"))
        edu = r["education"]
        if not is_placeholder(edu) and edu not in EDUCATION:
            found.append((n, f"Co4 education жагсаалтаас гадуур: {edu!r}"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid, name = r["unit_id"], r["unit_name"]
        if is_placeholder(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад алга: {uid!r}"))
        elif not is_placeholder(name) and name != units[uid]:
            found.append((n, f"A2 {uid} нэр таарахгүй: {name!r} ≠ {units[uid]!r}"))
    return found


# ------------------------------------------------------------------ Timeliness
STALE_BEFORE = date(2024, 9, 1)   # as-of-оос 2 жилийн өмнө


def check_timeliness(rows):
    # Формат буруу updated_at-ийг Validity (V8) барина — энд зөвхөн зөв огноог шалгана
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"])
        if d is not None and d < STALE_BEFORE:
            found.append((n, f"T1 updated_at хуучирсан (< 2024-09-01): {r['updated_at']}"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    key = lambda r: tuple(r[c].strip() for c in qi)
    counts = Counter(key(r) for _, r in rows)
    return [n for n, r in rows if counts[key(r)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
