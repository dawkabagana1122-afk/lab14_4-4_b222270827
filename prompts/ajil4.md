# Ажил 4 — Synthetic өгөгдөл + чанарын скрипт

- **AI:** ChatGPT (OpenAI), загвар **GPT-6**
- **Огноо:** 2026-12-12
- **Орчин:** шинэ чат
- **AI хийсэн:** зөвхөн `users.csv`-ийн өгөгдөл.
- **Өөрөө хийсэн:** `check_data.py` (AI-гүйгээр), `users-bad.csv` (гараар, санаатай алдаатай).

## Prompt v1

```
20 мөр зохиомол хэрэглэгчийн өгөгдлийг CSV хэлбэрээр үүсгэ.
Баганууд: name,email,age,country,role
PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх ёстой.
Зөвхөн CSV-г гарга.
```

Нас, и-мэйлийн давтагдашгүй байдал, хоосон утгын хориг зэрэг хязгаарлалтыг санаатайгаар
оруулаагүй: эхний хувилбараар AI юу үүсгэхийг `check_data.py`-аар шалгах зорилготой.

## AI-ийн хариу (түүхий) → `users.csv`

```
name,email,age,country,role
Alex Morgan,alex.morgan@example.com,24,USA,Developer
Emma Wilson,emma.wilson@example.com,29,Canada,Designer
Noah Bennett,noah.bennett@example.com,31,UK,Manager
Olivia Carter,olivia.carter@example.com,22,Australia,Student
Liam Foster,liam.foster@example.com,27,Germany,Tester
Sophia Reed,sophia.reed@example.com,26,France,Analyst
Ethan Brooks,ethan.brooks@example.com,34,Japan,Developer
Mia Collins,mia.collins@example.com,23,South Korea,Designer
Lucas Hayes,lucas.hayes@example.com,30,Netherlands,Admin
Isabella Price,isabella.price@example.com,25,Sweden,Student
Mason Cooper,mason.cooper@example.com,28,USA,Tester
Ava Mitchell,ava.mitchell@example.com,32,Canada,Manager
James Parker,james.parker@example.com,21,UK,Student
Charlotte Evans,charlotte.evans@example.com,35,Australia,Analyst
Benjamin Ward,benjamin.ward@example.com,29,Germany,Developer
Amelia Brooks,amelia.brooks@example.com,24,France,Designer
Henry Turner,henry.turner@example.com,33,Japan,Admin
Grace Phillips,grace.phillips@example.com,27,South Korea,Tester
Daniel Scott,daniel.scott@example.com,26,Netherlands,Manager
Lily Anderson,lily.anderson@example.com,20,Sweden,Student
```

## Шалгалтын үр дүн

| Файл | Команд | Үр дүн |
|---|---|---|
| `users-bad.csv` (гараар, 8 асуудал суулгасан) | `python3 check_data.py users-bad.csv` | **8/8 олдсон** — `results/check-bad.txt` |
| `users.csv` (AI, prompt v1) | `python3 check_data.py users.csv` | **Мөрийн тоо: 20, Нийт асуудал: 0** — `results/check-v1.txt` |

## Prompt v2 хэрэгтэй юу?

Үгүй. Эхний өгөгдөл `check_data.py`-ийн 5 шалгалтаар (мөрийн тоо, хоосон талбар,
и-мэйлийн формат, насны муж 0<age<120, и-мэйлийн давхардал) цэвэр гарсан тул дахин
үүсгэх шаардлагагүй.

## Ажиглалт

- «0 асуудал» нь зөвхөн скриптийн 5 дүрмийн хүрээнд цэвэр гэсэн үг. `role`-ийн утгын
  жагсаалт (Developer, Designer, Manager, Student, Tester, Analyst, Admin) ба `country`-г
  хязгаарласан дүрэм байхгүй тул эдгээр шалгагдаагүй.
- AI өгөгдлийг хэт «цэвэрхэн» үүсгэсэн: бүх нас 20–35 хооронд, бүх и-мэйл
  `нэр.овог@example.com` хэлбэртэй, улсууд давтагддаг. Зааг утга (1, 119), хоосон
  талбар гэх мэт edge-case байхгүй тул алдаа илрүүлэх скриптийг шалгахад ийм өгөгдөл
  дангаараа хангалтгүй — тиймээс `users-bad.csv`-г гараар бэлдсэн.
- PII: `example.com` нь баримтжуулалтад зориулагдсан домэйн, нэрс нь зохиомол — бодит
  хүний өгөгдөл AI-д өгөөгүй, AI-аас ч ирээгүй.