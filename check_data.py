import csv
import sys
import re 
# 1. Командын мөрөөс файлын нэрийг авна: python3 check_data.py users.csv
path = sys.argv[1]

# 2. CSV-г уншина. DictReader мөр бүрийг dict болгоно.
with open(path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

problems = []   # олдсон асуудал бүрийг энд нэмнэ

# Шалгалт 1: мөрийн тоо
print(f"Мөрийн тоо: {len(rows)}")
if len(rows) != 20:
    problems.append(f"Мөрийн тоо {len(rows)} — 20 байх ёстой")
seen = {}   # {и-мэйл: [мөрийн дугаарууд]}
for i, row in enumerate(rows, start=2):

    for col in ["name", "email", "age", "country", "role"]:
        value = (row.get(col) or "").strip()
        if value == "":
            problems.append(f"Мөр {i}: {col} хоосон")

    # Шалгалт 3: и-мэйлийн формат (хоосон бол 2-р шалгалт аль хэдийн барьсан)
    email = (row.get("email") or "").strip()
    if email and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        problems.append(f"Мөр {i}: email={email} — формат буруу")

    # Шалгалт 4: нас 0 < age < 120
    age_text = (row.get("age") or "").strip()
    if age_text:
        try:
            age = int(age_text)
            if not (0 < age < 120):
                problems.append(f"Мөр {i}: age={age} — мужаас гадуур")
        except ValueError:
            problems.append(f"Мөр {i}: age={age_text} — тоо биш")
            
    # Шалгалт 5-ын бэлтгэл: и-мэйл бүр аль мөрүүдэд гарсныг цуглуулна
    if email:
        seen.setdefault(email.lower(), []).append(i)

# Шалгалт 5: давхардал — 2+ мөрт гарсан и-мэйл
for email, lines in seen.items():
    if len(lines) > 1:
        nums = ", ".join(str(n) for n in lines)
        problems.append(f"Мөр {nums}: {email} давхардсан")

for p in problems:
    print(p)

print(f"Нийт асуудал: {len(problems)}")