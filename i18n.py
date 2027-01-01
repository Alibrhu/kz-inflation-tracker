"""All texts shown on the site, in Kazakh, Russian and English.

To change a text, edit it here. {curly} parts are filled in by app.py.
"""

# button label -> language code; the first one is the default
LANGUAGES = {"Қазақша": "kk", "Русский": "ru", "English": "en"}

MONTHS = {
    "kk": ["қаң", "ақп", "нау", "сәу", "мам", "мау", "шіл", "там", "қыр", "қаз", "қар", "жел"],
    "ru": ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}

TEXTS = {
    "ru": {
        "page_title": "Инфляция в Шымкенте",
        "title": "Сколько на самом деле дорожают продукты в Шымкенте",
        "subtitle": "Собираем цены из онлайн-каталога магазина и сравниваем с официальной инфляцией "
                    "Бюро национальной статистики (stat.gov.kz).",
        "badge": "Данные обновляются каждый день",
        "badge_paused": "Сбор цен приостановлен",
        "paused_note": "Последний полный сбор цен был **{date}**. После этого Glovo перестал отдавать каталог "
                       "программе, поэтому новые цены пока не появляются. Всё, что ниже, посчитано по собранным данным.",
        "kpi_days_sub": "с {start}",
        "updated": "Последний сбор цен: {date} · магазин: {stores}",

        "tab_overview": "Обзор",
        "tab_prices": "Цены на продукты",
        "tab_compare": "Сравнение с официальной",
        "tab_method": "Как это считается",

        "kpi_days": "Дней наблюдений",
        "kpi_products": "Товаров в каталоге",
        "kpi_real": "Наши цены: все товары равны",
        "kpi_weighted": "Наши цены: с учётом трат",
        "kpi_weighted_help": "Чем больше семьи тратят на группу продуктов, тем сильнее она влияет на число",
        "kpi_official_yoy": "Официально, за год",
        "kpi_official_yoy_help": "Шымкент, продовольственные товары, за 12 месяцев (на {month}). Рассчитано по месячным индексам stat.gov.kz",
        "kpi_real_help": "Изменение нашего индекса цен на продукты с {start}",

        "index_title": "Индекс наших цен и официальный темп роста",
        "index_caption": "100 = цены в первый день сбора. Синяя линия: каждый товар весит одинаково. Зелёная: важнее то, на что семьи "
                         "тратят больше. "
                         "Оранжевая пунктирная: как росли бы цены, если бы дорожали ровно с официальной скоростью.",
        "index_axis": "Индекс",
        "series_real": "Наши цены, все товары равны",
        "series_weighted": "Наши цены, с учётом трат",
        "series_official_pace": "Официальный темп ({rate} в год)",

        "findings": "Выводы",
        "f_change": "За **{days} дн.** наблюдений цены на продукты в нашей выборке изменились на **{real}**. "
                    "При официальном темпе инфляции ({rate} в год) за это же время рост составил бы **{expected}**.",
        "f_weighted": "Если учесть, на что семьи тратят больше, рост составит **{real}**. Больше всего в это число "
                      "внесла группа «{group}»: **{part} п.п.**",
        "f_changed_share": "Цена изменилась хотя бы раз только у **{share}** продуктов, которые продавались весь период.",
        "f_up": "Сильнее всего подорожали: {items}.",
        "f_down": "Сильнее всего подешевели: {items}.",
        "f_caveat": "⚠️ Данных пока меньше {min_days} дней, поэтому выводы предварительные: "
                    "за короткий срок на результат сильно влияют случайные скидки и смена ассортимента.",
        "f_monthly": "Месячное сравнение: в {month} наши цены изменились на **{real}**, официальные — на **{official}**.",
        "f_monthly_wait": "Первое помесячное сравнение с официальной статистикой появится, "
                          "когда накопится хотя бы один полный месяц данных.",

        "cat_chart_title": "Изменение цен по группам продуктов с начала сбора",
        "cat_chart_caption": "Учтены группы, где хотя бы {n} продукта продавались и в первую, и в последнюю неделю.",

        "prices_intro": "Выберите категорию и продукты, чтобы увидеть, как менялась их цена.",
        "category": "Категория",
        "all_food": "Все продукты",
        "products": "Продукты",
        "products_placeholder": "Выберите продукты",
        "products_help": "Можно выбрать до 8 продуктов. Начните печатать название, чтобы найти нужный.",
        "pick_products": "Выберите хотя бы один продукт выше.",
        "price_axis": "Цена, ₸",
        "movers_title": "Самые большие изменения цен",
        "movers_caption": "Первая и последняя цена каждого продукта за период наблюдений.",
        "col_product": "Продукт",
        "col_category": "Категория",
        "col_first": "Было, ₸",
        "col_last": "Стало, ₸",
        "col_change": "Изменение",
        "show_nonfood": "Показывать и непродовольственные товары (бытовая химия, корм и т. п.)",

        "compare_intro": "Официальная статистика выходит раз в месяц, поэтому сравниваем помесячно: "
                         "насколько цены выросли за месяц по сравнению с предыдущим.",
        "compare_title": "Рост цен на продукты за месяц, %",
        "series_official": "Официально (stat.gov.kz)",
        "series_real_monthly": "Наши данные",
        "monthly_axis": "Изменение к прошлому месяцу, %",
        "compare_wait": "Наши помесячные точки появятся, когда соберётся хотя бы {n} дней в двух месяцах подряд. "
                        "Сейчас видна только официальная линия.",
        "compare_table": "Таблица",
        "col_month": "Месяц",
        "col_official": "Официально",
        "col_real": "Наши данные",
        "col_weighted": "Наши, с учётом трат",
        "levels_title": "Сколько стоит в магазине и в среднем по городу",
        "levels_intro": "Статистика каждую неделю публикует средние цены в Шымкенте. Сравним их с нашим магазином.",
        "series_store": "Наш магазин в Glovo",
        "series_city": "Средняя по Шымкенту (stat.gov.kz)",
        "levels_caption": "Официальная цена указана за килограмм. Glovo единицу не пишет; мы считаем, что это тоже килограмм. "
                          "Источник: «Средние цены на социально-значимые продовольственные товары», stat.gov.kz.",
        "official_source": "Источник: Бюро национальной статистики, «Индекс цен на потребительские товары и услуги», "
                           "г. Шымкент, продовольственные товары.",
        "yoy_title": "Официальная инфляция за 12 месяцев, Шымкент",
        "series_food": "Продукты",
        "series_all": "Все товары и услуги",
        "yoy_axis": "К тому же месяцу прошлого года, %",

        "method_md": """
### Откуда цены
Программа (`scraper.py`) каждое утро открывала онлайн-каталог магазина **{stores}** в Glovo и записывала
цены всех товаров. С 30 декабря 2026 года Glovo отвечает программе отказом. Обходить запрет мы не станем,
поэтому сбор приостановлен. Все собранные цены лежат в файле `data/prices.csv`. Дни, когда каталог
загрузился не полностью (28 и 29 декабря), в расчёт не входят.

### Как считается «наш» индекс
1. Берём только продукты питания: бытовую химию, гигиену, корм для животных и игрушки убираем.
2. Убираем товары, которых в этот день не было в наличии.
3. Каждый день смотрим, во сколько раз изменилась цена каждого продукта. Если продукт пропал на несколько
   дней, помним его последнюю цену и сравниваем с ней, когда он вернётся.
4. Усредняем эти изменения (среднее геометрическое; так дешёвая жвачка и дорогой кофе весят одинаково).
5. Перемножаем дневные изменения — получается индекс: 100 в первый день, 101 значит «на 1% дороже».

До января 2027 года мы сравнивали только соседние дни и теряли изменения цен у товаров, которые временно
пропадали. Теперь ошибка исправлена.

### Индекс с учётом трат
Семья тратит на овощи гораздо больше, чем на жвачку. Поэтому второй индекс (зелёная линия) сначала считает
изменение цен внутри каждой группы продуктов, а потом складывает группы с весами. Вес группы мы
**оценили сами**: статистика публикует рост цен группы и её вклад в инфляцию, а вклад, делённый на рост, даёт вес.
Веса средние по Казахстану. Свежего мяса в магазине почти нет, поэтому оно не учтено.

### Откуда официальные данные
С сайта Бюро национальной статистики: таблица «Индекс цен на потребительские товары и услуги»
по г. Шымкент, строка «Продовольственные товары» (`update_official_cpi.py`). Средние цены отдельных продуктов по городу:
еженедельная таблица «Средние цены на социально-значимые продовольственные товары» (`update_official_weekly.py`).

### Ограничения
- Это **один магазин**, а не весь город. Официальная статистика собирает цены во многих местах.
- Онлайн-цены могут отличаться от цен на полке.
- Индекс с учётом трат сильно зависит от нескольких овощей: без огурцов он был бы почти вдвое ниже.
- Три месяца осени и зимы: это в основном сезонные изменения, а не годовая инфляция.
""",
        "no_data": "Данных о ценах пока нет. Они появятся после первого автоматического сбора.",
        "too_little_data": "Пока собран только один день цен. Графики изменений появятся со второго дня.",
        "no_official": "Файл с официальной статистикой не найден. Запустите `python update_official_cpi.py`.",
        "footer": "Некоммерческий студенческий проект. {article} · Код и данные: {repo}.",
        "article": "Статья о результатах",
    },
    "en": {
        "page_title": "Shymkent inflation",
        "title": "How fast are food prices really rising in Shymkent?",
        "subtitle": "We collect prices from a supermarket's online catalog and compare them with the "
                    "official inflation figures from the Bureau of National Statistics (stat.gov.kz).",
        "badge": "Updated every day",
        "badge_paused": "Price collection paused",
        "paused_note": "The last complete collection was on **{date}**. After that Glovo stopped serving the catalog "
                       "to our script, so no new prices are coming in. Everything below uses the data collected so far.",
        "kpi_days_sub": "since {start}",
        "updated": "Last price collection: {date} · store: {stores}",

        "tab_overview": "Overview",
        "tab_prices": "Food prices",
        "tab_compare": "Real vs official",
        "tab_method": "Methodology",

        "kpi_days": "Days observed",
        "kpi_products": "Products in catalog",
        "kpi_real": "Our prices, equal weights",
        "kpi_weighted": "Our prices, spending weights",
        "kpi_weighted_help": "The more households spend on a food group, the more it counts",
        "kpi_official_yoy": "Official, 12 months",
        "kpi_official_yoy_help": "Shymkent, food products, over 12 months (as of {month}). Computed from stat.gov.kz monthly indices",
        "kpi_real_help": "Change of our food price index since {start}",

        "index_title": "Our price index vs the official pace",
        "index_caption": "100 = prices on the first day. Blue: every product counts equally. Green: what households spend more on counts more. "
                         "Dashed orange line: where prices would be if they rose exactly at the official rate.",
        "index_axis": "Index",
        "series_real": "Our prices, equal weights",
        "series_weighted": "Our prices, spending weights",
        "series_official_pace": "Official pace ({rate} per year)",

        "findings": "Key findings",
        "f_change": "Over **{days} days** of observation, food prices in our sample changed by **{real}**. "
                    "At the official inflation rate ({rate} per year) they would have changed by **{expected}**.",
        "f_weighted": "Weighted by what households spend, the change is **{real}**. The biggest contributor is "
                      "“{group}”: **{part} pp**.",
        "f_changed_share": "Only **{share}** of the products sold throughout the period changed price at least once.",
        "f_up": "Biggest price increases: {items}.",
        "f_down": "Biggest price decreases: {items}.",
        "f_caveat": "⚠️ We have fewer than {min_days} days of data, so these findings are preliminary: "
                    "over a short period random discounts and catalog changes matter a lot.",
        "f_monthly": "Monthly comparison: in {month} our prices changed by **{real}**, official ones by **{official}**.",
        "f_monthly_wait": "The first month-by-month comparison with official statistics will appear "
                          "once we have at least one full month of data.",

        "cat_chart_title": "Price change by food group since start",
        "cat_chart_caption": "Only groups with at least {n} products sold in both the first and the last week.",

        "prices_intro": "Pick a category and products to see how their prices changed.",
        "category": "Category",
        "all_food": "All food",
        "products": "Products",
        "products_placeholder": "Choose products",
        "products_help": "Up to 8 products. Start typing a name to find it.",
        "pick_products": "Pick at least one product above.",
        "price_axis": "Price, ₸",
        "movers_title": "Biggest price changes",
        "movers_caption": "First and last price of each product during the observation period.",
        "col_product": "Product",
        "col_category": "Category",
        "col_first": "Before, ₸",
        "col_last": "Now, ₸",
        "col_change": "Change",
        "show_nonfood": "Also show non-food items (household goods, pet food, etc.)",

        "compare_intro": "Official statistics come out once a month, so we compare month by month: "
                         "how much prices rose compared to the previous month.",
        "compare_title": "Monthly food price change, %",
        "series_official": "Official (stat.gov.kz)",
        "series_real_monthly": "Our data",
        "monthly_axis": "Change vs previous month, %",
        "compare_wait": "Our monthly points will appear once we have at least {n} days in two consecutive months. "
                        "For now only the official line is shown.",
        "compare_table": "Table",
        "col_month": "Month",
        "col_official": "Official",
        "col_real": "Our data",
        "col_weighted": "Ours, spending weights",
        "levels_title": "Store price vs city average",
        "levels_intro": "The statistics bureau publishes average prices in Shymkent every week. Here they are next to our store.",
        "series_store": "Our store on Glovo",
        "series_city": "Shymkent average (stat.gov.kz)",
        "levels_caption": "Official prices are per kilogram. Glovo does not state the unit; we assume it is a kilogram too. "
                          "Source: “Average prices of socially important foods”, stat.gov.kz.",
        "official_source": "Source: Bureau of National Statistics, “Consumer price index”, Shymkent, food products.",
        "yoy_title": "Official 12-month inflation, Shymkent",
        "series_food": "Food",
        "series_all": "All goods and services",
        "yoy_axis": "Vs same month last year, %",

        "method_md": """
### Where prices come from
Every morning a script (`scraper.py`) opened the online catalog of **{stores}** on Glovo and recorded the price
of every product. Since 30 December 2026 Glovo has refused the script's requests. We will not work around that,
so collection is paused. All collected prices are in `data/prices.csv`. Days when only part of the catalog
loaded (28 and 29 December) are left out.

### How “our” index is calculated
1. Keep food only: household chemicals, hygiene, pet food and toys are removed.
2. Drop products that were out of stock that day.
3. For each day compute how much each price changed. If a product disappears for a few days, we keep its last price
   and compare with it when the product returns.
4. Average those changes (geometric mean, so cheap gum and expensive coffee count equally).
5. Multiply the daily changes together. That gives an index: 100 on the first day, 101 means “1% more expensive”.

Before January 2027 we compared only neighbouring days and lost price changes of products that were temporarily
missing. That error is now fixed.

### The spending-weighted index
A household spends far more on vegetables than on chewing gum. The second index (green line) first measures price
change within each food group and then adds the groups up with weights. The weights are **our own estimate**: the
bureau publishes each group's price growth and its contribution to inflation, and contribution divided by growth
gives the weight. They are averages for Kazakhstan. The store sells almost no fresh meat, so meat is left out.

### Where official data comes from
From the Bureau of National Statistics: the table “Consumer price index” for Shymkent, row “Food products”.
(`update_official_cpi.py`). City average prices of single foods come from the weekly table “Average prices of
socially important foods” (`update_official_weekly.py`).

### Limitations
- This is **one store**, not the whole city. Official statistics collect prices in many places.
- Online prices can differ from shelf prices.
- The weighted index depends heavily on a few vegetables: without cucumbers it would be almost half as high.
- Three months of autumn and winter show mostly seasonal change, not annual inflation.
""",
        "no_data": "No price data yet. It will appear after the first automatic collection.",
        "too_little_data": "Only one day of prices so far. Change charts will appear from the second day.",
        "no_official": "Official statistics file not found. Run `python update_official_cpi.py`.",
        "footer": "Non-commercial student project. {article} · Code and data: {repo}.",
        "article": "Article with the results (in Russian)",
    },
}

TEXTS["kk"] = {
    "page_title": "Шымкенттегі инфляция",
    "title": "Шымкентте азық-түлік шын мәнінде қаншалықты қымбаттап жатыр",
    "subtitle": "Дүкеннің онлайн-каталогындағы бағаларды жинап, Ұлттық статистика бюросының "
                "(stat.gov.kz) ресми инфляциясымен салыстырамыз.",
    "badge": "Деректер күн сайын жаңартылады",
    "badge_paused": "Баға жинау уақытша тоқтатылды",
    "paused_note": "Бағалар соңғы рет толық жиналған күн: **{date}**. Содан кейін Glovo каталогты бағдарламаға бермейтін "
                   "болды, сондықтан жаңа бағалар әзірге түспейді. Төмендегінің бәрі жиналған деректер бойынша есептелген.",
    "kpi_days_sub": "{start} бастап",
    "updated": "Бағалар соңғы рет жиналған күн: {date} · дүкен: {stores}",

    "tab_overview": "Шолу",
    "tab_prices": "Азық-түлік бағалары",
    "tab_compare": "Ресми деректермен салыстыру",
    "tab_method": "Қалай есептеледі",

    "kpi_days": "Бақылау күндері",
    "kpi_products": "Каталогтағы тауарлар",
    "kpi_real": "Біздің бағалар: барлық тауар тең",
    "kpi_weighted": "Біздің бағалар: шығынды ескергенде",
    "kpi_weighted_help": "Отбасылар өнім тобына неғұрлым көп жұмсаса, ол санға соғұрлым көп әсер етеді",
    "kpi_official_yoy": "Ресми, 12 айда",
    "kpi_official_yoy_help": "Шымкент, азық-түлік тауарлары, 12 айдағы өзгеріс ({month} бойынша). "
                             "stat.gov.kz айлық индекстері бойынша есептелген",
    "kpi_real_help": "{start} бастап біздің азық-түлік баға индексінің өзгерісі",

    "index_title": "Біздің баға индексі және ресми өсу қарқыны",
    "index_caption": "100 = жинаудың бірінші күніндегі бағалар. Көк сызық: әр тауардың салмағы бірдей. Жасыл: отбасылар көбірек "
                     "жұмсайтын өнімдер маңыздырақ. "
                     "Қызғылт сары үзік сызық: бағалар дәл ресми қарқынмен өссе, қандай болар еді.",
    "index_axis": "Индекс",
    "series_real": "Біздің бағалар, барлық тауар тең",
    "series_weighted": "Біздің бағалар, шығынды ескергенде",
    "series_official_pace": "Ресми қарқын (жылына {rate})",

    "findings": "Қорытындылар",
    "f_change": "**{days} күн** бақылау ішінде біздің іріктемедегі азық-түлік бағалары **{real}** өзгерді. "
                "Ресми инфляция қарқынымен (жылына {rate}) осы уақытта өсім **{expected}** болар еді.",
    "f_weighted": "Отбасылардың неге көбірек жұмсайтынын ескерсек, өсім **{real}** болады. Бұған ең көп үлес қосқан топ: "
                  "«{group}», **{part} п.т.**",
    "f_changed_share": "Бүкіл кезең бойы сатылған өнімдердің тек **{share}** бағасы кемінде бір рет өзгерді.",
    "f_up": "Ең көп қымбаттағандар: {items}.",
    "f_down": "Ең көп арзандағандар: {items}.",
    "f_caveat": "⚠️ Деректер әлі {min_days} күннен аз, сондықтан қорытындылар алдын ала: "
                "қысқа мерзімде нәтижеге кездейсоқ жеңілдіктер мен ассортименттің өзгеруі қатты әсер етеді.",
    "f_monthly": "Айлық салыстыру: {month} айында біздің бағалар **{real}**, ресми бағалар **{official}** өзгерді.",
    "f_monthly_wait": "Ресми статистикамен алғашқы айлық салыстыру кемінде бір толық айдың деректері "
                      "жиналғанда пайда болады.",

    "cat_chart_title": "Жинау басталғаннан бері өнім топтары бойынша баға өзгерісі",
    "cat_chart_caption": "Бірінші аптада да, соңғы аптада да кемінде {n} өнімі сатылған топтар ғана ескерілді.",

    "prices_intro": "Бағасы қалай өзгергенін көру үшін санат пен өнімдерді таңдаңыз.",
    "category": "Санат",
    "all_food": "Барлық азық-түлік",
    "products": "Өнімдер",
    "products_placeholder": "Өнімдерді таңдаңыз",
    "products_help": "8 өнімге дейін таңдауға болады. Қажеттісін табу үшін атауын тере бастаңыз.",
    "pick_products": "Жоғарыдан кемінде бір өнім таңдаңыз.",
    "price_axis": "Бағасы, ₸",
    "movers_title": "Ең үлкен баға өзгерістері",
    "movers_caption": "Бақылау кезеңіндегі әр өнімнің алғашқы және соңғы бағасы.",
    "col_product": "Өнім",
    "col_category": "Санат",
    "col_first": "Бұрын, ₸",
    "col_last": "Қазір, ₸",
    "col_change": "Өзгеріс",
    "show_nonfood": "Азық-түлік емес тауарларды да көрсету (тұрмыстық химия, жануарларға жем т.б.)",

    "compare_intro": "Ресми статистика айына бір рет шығады, сондықтан айлап салыстырамыз: "
                     "бағалар алдыңғы аймен салыстырғанда қаншаға өсті.",
    "compare_title": "Азық-түлік бағасының айлық өсуі, %",
    "series_official": "Ресми (stat.gov.kz)",
    "series_real_monthly": "Біздің деректер",
    "monthly_axis": "Алдыңғы аймен салыстырғанда, %",
    "compare_wait": "Біздің айлық нүктелер қатарынан екі айда кемінде {n} күннің деректері жиналғанда пайда болады. "
                    "Әзірге тек ресми сызық көрсетілген.",
    "compare_table": "Кесте",
    "col_month": "Ай",
    "col_official": "Ресми",
    "col_real": "Біздің деректер",
    "col_weighted": "Біздікі, шығынды ескергенде",
    "levels_title": "Дүкендегі баға және қала бойынша орташа баға",
    "levels_intro": "Статистика бюросы Шымкенттегі орташа бағаларды апта сайын жариялайды. Оларды біздің дүкенмен салыстырайық.",
    "series_store": "Біздің дүкен, Glovo",
    "series_city": "Шымкент бойынша орташа (stat.gov.kz)",
    "levels_caption": "Ресми баға бір килограмға көрсетілген. Glovo өлшем бірлігін жазбайды; біз оны да килограмм деп есептейміз. "
                      "Дереккөз: «Әлеуметтік маңызы бар азық-түлік тауарларының орташа бағалары», stat.gov.kz.",
    "official_source": "Дереккөз: Ұлттық статистика бюросы, «Тұтыну тауарлары мен қызметтерге баға индексі», "
                       "Шымкент қ., азық-түлік тауарлары.",
    "yoy_title": "12 айдағы ресми инфляция, Шымкент",
    "series_food": "Азық-түлік",
    "series_all": "Барлық тауарлар мен қызметтер",
    "yoy_axis": "Өткен жылдың сол айымен салыстырғанда, %",

    "method_md": """
### Бағалар қайдан алынады
Бағдарлама (`scraper.py`) күн сайын таңертең Glovo-дағы **{stores}** дүкенінің онлайн-каталогын ашып,
барлық тауардың бағасын жазып алатын. 2026 жылғы 30 желтоқсаннан бері Glovo бағдарламаға рұқсат бермейді.
Біз бұл тыйымды айналып өтпейміз, сондықтан баға жинау тоқтатылды. Жиналған бағалар `data/prices.csv`
файлында сақталған. Каталог толық жүктелмеген күндер (28 және 29 желтоқсан) есепке алынбайды.

### «Біздің» индекс қалай есептеледі
1. Тек азық-түлікті аламыз: тұрмыстық химия, гигиена, жануарларға жем және ойыншықтар алынып тасталады.
2. Сол күні сатылымда болмаған тауарларды алып тастаймыз.
3. Күн сайын әр өнімнің бағасы неше есе өзгергенін қараймыз. Өнім бірнеше күнге жоғалып кетсе, соңғы бағасын
   есте сақтап, қайта пайда болғанда сонымен салыстырамыз.
4. Осы өзгерістердің орташасын аламыз (геометриялық орта; сонда арзан сағыз бен қымбат кофе бірдей ескеріледі).
5. Күндік өзгерістерді бір-біріне көбейтеміз — индекс шығады: бірінші күні 100, 101 «1%-ға қымбат» дегенді білдіреді.

2027 жылғы қаңтарға дейін біз тек көршілес күндерді салыстырып, уақытша жоғалған тауарлардың баға өзгерісін
жоғалтып алатынбыз. Енді бұл қате түзетілді.

### Шығынды ескеретін индекс
Отбасы көкөніске сағызға қарағанда әлдеқайда көп жұмсайды. Сондықтан екінші индекс (жасыл сызық) алдымен әр өнім
тобындағы баға өзгерісін есептейді, содан кейін топтарды салмағымен қосады. Салмақтарды **өзіміз бағаладық**:
статистика топтың баға өсімін және оның инфляцияға қосқан үлесін жариялайды, үлесті өсімге бөлсек, салмақ шығады.
Салмақтар Қазақстан бойынша орташа. Дүкенде жаңа сойылған ет жоқтың қасы, сондықтан ет есепке алынбады.

### Ресми деректер қайдан алынады
Ұлттық статистика бюросының сайтынан: Шымкент қ. бойынша «Тұтыну тауарлары мен қызметтерге баға индексі»
кестесі, «Азық-түлік тауарлары» жолы (`update_official_cpi.py`). Жекелеген өнімдердің қала бойынша орташа бағасы апталық
кестеден алынады (`update_official_weekly.py`).

### Шектеулер
- Бұл бүкіл қала емес, **бір дүкен**. Ресми статистика бағаларды көп жерден жинайды.
- Онлайн бағалар сөредегі бағалардан өзгеше болуы мүмкін.
- Шығынды ескеретін индекс бірнеше көкөніске қатты тәуелді: қиярсыз ол екі есеге жуық төмен болар еді.
- Үш ай күз бен қыс: бұл жылдық инфляция емес, негізінен маусымдық өзгерістер.
""",
    "no_data": "Бағалар туралы деректер әлі жоқ. Олар алғашқы автоматты жинаудан кейін пайда болады.",
    "too_little_data": "Әзірге бағалар тек бір күн жиналды. Өзгеріс графиктері екінші күннен бастап пайда болады.",
    "no_official": "Ресми статистика файлы табылмады. `python update_official_cpi.py` іске қосыңыз.",
    "footer": "{article} · Коммерциялық емес студенттік жоба. Код пен деректер: {repo}.",
    "article": "Нәтижелер туралы мақала (орысша)",
}

# product groups from basket.py
GROUPS = {
    "ru": {"vegetables": "Овощи", "fruit": "Фрукты", "bread": "Хлеб и выпечка", "milk": "Молоко и сливки",
           "fermented": "Йогурт, кефир, сметана", "cheese": "Сыр и творог", "eggs": "Яйца", "oils": "Масло",
           "sugar": "Сахар", "sausage": "Колбасы и сосиски", "meat_ready": "Пельмени, тушёнка, паштеты", "fish": "Рыба",
           "cereals": "Крупы, мука, хлопья", "pasta": "Макароны и лапша", "canned": "Овощные консервы и заморозка",
           "sauces": "Соусы", "spices": "Специи и добавки", "sweets": "Сладости", "chips": "Чипсы и сухарики",
           "nuts": "Орехи и семечки", "icecream": "Мороженое", "coffee_tea": "Чай и кофе", "drinks": "Вода, соки, напитки",
           "baby": "Детское питание", "rest": "Остальные продукты", "other": "Прочее",
           "nonfood": "Непродовольственные товары", "alcohol": "Алкоголь"},
    "en": {"vegetables": "Vegetables", "fruit": "Fruit", "bread": "Bread and pastry", "milk": "Milk and cream",
           "fermented": "Yoghurt, kefir, sour cream", "cheese": "Cheese and curd", "eggs": "Eggs", "oils": "Butter and oil",
           "sugar": "Sugar", "sausage": "Sausages", "meat_ready": "Dumplings, canned meat", "fish": "Fish",
           "cereals": "Cereals and flour", "pasta": "Pasta and noodles", "canned": "Canned and frozen vegetables",
           "sauces": "Sauces", "spices": "Spices and additives", "sweets": "Sweets", "chips": "Chips and croutons",
           "nuts": "Nuts and seeds", "icecream": "Ice cream", "coffee_tea": "Tea and coffee", "drinks": "Water, juice, soft drinks",
           "baby": "Baby food", "rest": "Other food", "other": "Other", "nonfood": "Non-food", "alcohol": "Alcohol"},
    "kk": {"vegetables": "Көкөністер", "fruit": "Жемістер", "bread": "Нан және тоқаш", "milk": "Сүт және кілегей",
           "fermented": "Йогурт, айран, қаймақ", "cheese": "Ірімшік және сүзбе", "eggs": "Жұмыртқа", "oils": "Май",
           "sugar": "Қант", "sausage": "Шұжық және сосиска", "meat_ready": "Тұшпара, ет консервілері", "fish": "Балық",
           "cereals": "Жарма, ұн, үлпек", "pasta": "Макарон және кеспе", "canned": "Консервіленген, мұздатылған көкөніс",
           "sauces": "Тұздықтар", "spices": "Дәмдеуіштер", "sweets": "Тәттілер", "chips": "Чипсы және кептірілген нан",
           "nuts": "Жаңғақ пен шемішке", "icecream": "Балмұздақ", "coffee_tea": "Шай және кофе", "drinks": "Су, шырын, сусындар",
           "baby": "Балалар тағамы", "rest": "Басқа азық-түлік", "other": "Басқа",
           "nonfood": "Азық-түлік емес тауарлар", "alcohol": "Алкоголь"},
}

# official weekly product -> (the same product's name in the store, name in each language)
STAPLES = {
    "Огурцы": ("огурцы", {"ru": "Огурцы", "en": "Cucumbers", "kk": "Қияр"}),
    "Помидоры": ("помидоры тепличные", {"ru": "Помидоры", "en": "Tomatoes", "kk": "Қызанақ"}),
    "Лук репчатый": ("лук репчатый", {"ru": "Лук", "en": "Onions", "kk": "Пияз"}),
    "Морковь": ("морковь", {"ru": "Морковь", "en": "Carrots", "kk": "Сәбіз"}),
    "Картофель": ("картофель", {"ru": "Картофель", "en": "Potatoes", "kk": "Картоп"}),
    "Яблоки": ("яблоки красные", {"ru": "Яблоки", "en": "Apples", "kk": "Алма"}),
}
