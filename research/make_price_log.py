"""
Creates research/weekly_price_log.xlsx: an empty table for writing down prices by hand once a week.
Do not run it again after you have started filling the table in: it would be overwritten.
"""

import datetime as dt
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "weekly_price_log.xlsx"
if OUT.exists() and "--force" not in sys.argv:
    raise SystemExit(f"{OUT} already exists. Add --force to overwrite it.")

WEEKS, FIRST = 13, dt.date(2027, 1, 2)   # Saturdays, January-March 2027
# product, what to look for, amount in the pack, unit, the same product in the official weekly table
ITEMS = [
    ("Огурцы", "самые обычные, на вес", 1, "кг", "Огурцы"),
    ("Помидоры", "самые обычные, на вес", 1, "кг", "Помидоры"),
    ("Лук", "репчатый, на вес", 1, "кг", "Лук репчатый"),
    ("Морковь", "немытая, на вес", 1, "кг", "Морковь"),
    ("Картофель", "на вес", 1, "кг", "Картофель"),
    ("Капуста", "белокочанная, на вес", 1, "кг", "Капуста белокочанная"),
    ("Яблоки", "один и тот же сорт", 1, "кг", "Яблоки"),
    ("Бананы", "на вес", 1, "кг", None),
    ("Говядина с костями", "одна и та же часть туши", 1, "кг", "Говядина с костями"),
    ("Говядина без костей", "одна и та же часть туши", 1, "кг", "Говядина бескостная"),
    ("Баранина", "одна и та же часть туши", 1, "кг", "Баранина, включая бескостную"),
    ("Курица целая", "одна марка", 1, "кг", "Куры"),
    ("Куриные окорочка", "одна марка", 1, "кг", "Мясо кур (бедро"),
    ("Колбаса варёная", "одна марка", 1, "кг", None),
    ("Молоко", "одна марка, 2,5–3,2%", 1, "л", "Молоко (пастеризованное"),
    ("Кефир", "одна марка, 2,5%", 1, "л", "Кефир 2-3% жирности, литр"),
    ("Сметана", "одна марка; у официальной цены жирность не указана", 1, "кг", "Сметана"),
    ("Творог", "одна марка, 5–9%", 1, "кг", "Творог 5-9% жирности"),
    ("Сыр твёрдый", "одна марка", 1, "кг", "Сыр твердый, полутвердый"),
    ("Масло сливочное", "одна марка, 72,5–82%", 1, "кг", "Масло сливочное"),
    ("Яйца", "категория С1, десяток", 1, "десяток", "Яйца, 1 категории, десяток"),
    ("Хлеб белый", "обычная булка; впишите вес", 1, "кг", "Хлеб пшеничный из муки перво"),
    ("Мука", "первый сорт; впишите вес пакета", 1, "кг", "Мука пшеничная первого сорта"),
    ("Рис", "одна марка или на вес", 1, "кг", "Рис шлифованный"),
    ("Гречка", "одна марка или на вес", 1, "кг", "Крупа гречневая"),
    ("Рожки", "одна марка или на вес", 1, "кг", "Рожки"),
    ("Сахар", "песок", 1, "кг", "Сахар-песок"),
    ("Масло подсолнечное", "одна марка", 1, "л", "Масло подсолнечное, литр"),
    ("Чай чёрный", "одна марка; впишите вес пачки", 0.1, "кг", "Чай черный"),
]
official = pd.read_csv(ROOT / "data" / "official_weekly.csv")
official = official[official["date"] == "2026-12-29"].set_index("product")["shymkent_kzt"]


def official_price(name):
    hit = [v for k, v in official.items() if name and k.startswith(name)]
    if name and len(hit) != 1:
        raise SystemExit(f"{name}: {len(hit)} matches in the official table")
    return float(hit[0]) if hit else None


F = "Arial"
head = Font(name=F, bold=True, color="FFFFFF")
head_fill = PatternFill("solid", start_color="0B4F7C")
fill_in = PatternFill("solid", start_color="FFF8D6")
thin = Border(*[Side(style="thin", color="D5DDE3")] * 4)
wrap = Alignment(wrap_text=True, vertical="center")

wb = Workbook()
ws = wb.active
ws.title = "Как заполнять"
LINES = [
    ("Как записывать цены раз в неделю", True),
    ("1. Выберите один магазин или базар и ходите всегда туда же, лучше в субботу.", False),
    ("2. На листе «Цены» впишите в жёлтые клетки марку и размер упаковки. Дальше берите всегда тот же товар.", False),
    ("3. Запишите цену с ценника в колонку этой недели. Если была скидка, пишите цену со скидкой и сделайте пометку в «Заметках».", False),
    ("4. Товара нет? Оставьте клетку пустой. Ноль не ставьте.", False),
    ("5. В первую неделю постарайтесь найти все товары: с ней сравниваются все остальные.", False),
    ("6. Сфотографируйте ценники. Фото докажут, что цены настоящие.", False),
    ("Остальное таблица посчитает сама на листе «Итоги».", False),
    ("", False),
    ("Пример строки (числа выдуманы)", True),
    ("Молоко | марка «Пример», 2,5% | в упаковке 0,9 | л | неделя 1: 620 | неделя 2: 620 | неделя 3: 645", False),
    ("", False),
    ("Откуда официальные цены", True),
    ("Бюро национальной статистики, средние цены на социально-значимые продовольственные товары, Шымкент, 29 декабря 2026 года. "
     "Новые цены выходят каждую неделю: https://stat.gov.kz/ru/industries/economy/prices/spreadsheets/?name=19060", False),
]
for i, (text, bold) in enumerate(LINES, 1):
    c = ws.cell(i, 1, text)
    c.font, c.alignment = Font(name=F, bold=bold, size=14 if i == 1 else 11), Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 110

ws = wb.create_sheet("Цены")
cols = ["№", "Продукт", "Что искать", "Ваша марка или сорт", "Сколько в упаковке", "Единица"]
W0 = len(cols) + 1                       # first week column
NOTE = W0 + WEEKS
for j, t in enumerate(cols + [FIRST + dt.timedelta(weeks=k) for k in range(WEEKS)] + ["Заметки"], 1):
    c = ws.cell(1, j, t)
    c.font, c.fill, c.border = head, head_fill, thin
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    if W0 <= j < NOTE:
        c.number_format = "DD.MM.YYYY"
for i, (name, look, amount, unit, _) in enumerate(ITEMS, 2):
    for j, v in enumerate([i - 1, name, look, None, amount, unit] + [None] * (WEEKS + 1), 1):
        c = ws.cell(i, j, v)
        c.font, c.border, c.alignment = Font(name=F, color="0000FF" if j == 5 else "000000"), thin, wrap
        if j in (4, 5) or j >= W0:
            c.fill = fill_in
        if W0 <= j < NOTE:
            c.number_format = "#,##0"
for j, w in enumerate([5, 22, 34, 24, 12, 10] + [12] * WEEKS + [30], 1):
    ws.column_dimensions[L(j)].width = w
ws.row_dimensions[1].height = 32
ws.freeze_panes = ws.cell(2, W0)
last = len(ITEMS) + 1

calc = wb.create_sheet("Расчёт")
calc["A1"] = "Служебный лист, заполнять не нужно: логарифм отношения цены к цене первой недели"
calc["A1"].font = Font(name=F, italic=True)
for i in range(2, last + 1):
    calc.cell(i, 1, f"='Цены'!B{i}").font = Font(name=F)
    for k in range(WEEKS):
        p, b = f"'Цены'!{L(W0 + k)}{i}", f"'Цены'!${L(W0)}{i}"
        c = calc.cell(i, 2 + k, f'=IF(AND(ISNUMBER({p}),ISNUMBER({b})),IF(AND({p}>0,{b}>0),LN({p}/{b}),""),"")')
        c.font, c.number_format = Font(name=F), "0.000"
calc.column_dimensions["A"].width = 24

ws = wb.create_sheet("Итоги", 2)
ws["A1"] = "Индекс цен по неделям (первая неделя = 100)"
ws["A1"].font = Font(name=F, bold=True, size=14)
for j, t in enumerate(["Неделя", "Индекс", "Товаров в расчёте"], 1):
    c = ws.cell(2, j, t)
    c.font, c.fill, c.alignment = head, head_fill, wrap
for k in range(WEEKS):
    r, rng = 3 + k, f"'Расчёт'!{L(2 + k)}2:{L(2 + k)}{last}"
    ws.cell(r, 1, f"='Цены'!{L(W0 + k)}1").number_format = "DD.MM.YYYY"
    ws.cell(r, 2, f'=IF(COUNT({rng})=0,"",100*EXP(AVERAGE({rng})))').number_format = "0.0"
    ws.cell(r, 3, f"=COUNT({rng})").number_format = "0"
    for j in (1, 2, 3):
        ws.cell(r, j).font, ws.cell(r, j).border = Font(name=F), thin
t0 = 3 + WEEKS + 2
ws.cell(t0 - 1, 1, "По товарам").font = Font(name=F, bold=True, size=14)
for j, t in enumerate(["Продукт", "Первая цена, ₸", "Последняя цена, ₸", "Изменение", "Последняя цена за кг, л или десяток, ₸",
                       "Официально 29.12.2026, ₸", "Ваша цена к официальной, раз"], 1):
    c = ws.cell(t0, j, t)
    c.font, c.fill, c.alignment = head, head_fill, wrap
a, z = L(W0), L(NOTE - 1)
for i, (_, _, _, _, off) in enumerate(ITEMS, 2):
    r, rng = t0 + i - 1, f"'Цены'!{a}{i}:{z}{i}"
    values = [f"='Цены'!B{i}", f"=IF(ISNUMBER('Цены'!{a}{i}),'Цены'!{a}{i},\"\")", f'=IF(COUNT({rng})=0,"",LOOKUP(9.9E+307,{rng}))',
              f'=IF(OR(B{r}="",C{r}=""),"",C{r}/B{r}-1)', f"=IF(C{r}=\"\",\"\",C{r}/'Цены'!E{i})", official_price(off),
              f'=IF(OR(E{r}="",F{r}=""),"",E{r}/F{r})']
    for j, (v, fmt) in enumerate(zip(values, ["General", "#,##0", "#,##0", "+0.0%;-0.0%;0.0%", "#,##0", "#,##0", "0.0"]), 1):
        c = ws.cell(r, j, v)
        c.font, c.number_format, c.border = Font(name=F), fmt, thin
ws.conditional_formatting.add(f"D{t0 + 1}:D{t0 + len(ITEMS)}", CellIsRule(operator="between", formula=["0.1", "99"],
                                                                         font=Font(name=F, color="C0392B", bold=True)))
ws.cell(t0 + len(ITEMS) + 2, 1, "Официальные цены: stat.gov.kz, Шымкент, 29 декабря 2026 года. Для бананов и колбасы "
                                "в еженедельной таблице цены нет.").font = Font(name=F, italic=True)
for j, w in enumerate([24, 14, 18, 12, 22, 20, 20], 1):
    ws.column_dimensions[L(j)].width = w
ws.row_dimensions[t0].height = 48
wb.move_sheet("Расчёт", 1)
wb.save(OUT)
print("Saved", OUT, len(ITEMS), "products")
