"""Слайды 7–12: бизнес-способности, что меняет ИИ, Canvas, сегменты, деньги."""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deck_kit import (ACCENT, ACCENT_DARK, AMBER, BORDER, BORDER_DARK, CARD,
                      CONTENT_W, INK, INK_SOFT, LIGHT, LIGHT_MUTED, MARGIN, MINT,
                      MINT_LIGHT, MUTED, NAVY, PAPER, ROSE, SOFT_BLUE, TRACK, W,
                      footer_note, header, rect, table_rows, text)


MATURITY = {
    "works": ("Работает", MINT),
    "partial": ("Частично", AMBER),
    "people": ("Нужны люди", ACCENT),
    "none": ("Отсутствует", ROSE),
}


def slide_capabilities(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 1, ч. 1 · Архитектура",
           "Карта бизнес-способностей: что уже есть, а что создавать", 7)
    cells = [
        ("Адаптивные траектории", "диагностика, маршрут, перестроение", "works"),
        ("База знаний курса", "индексация, RAG, версии, привязка к навыкам", "people"),
        ("Автопроверка и рубрики", "код и открытые ответы, объяснение оценки", "works"),
        ("Learning analytics", "тепловая карта, прогноз риска, отчёты", "people"),
        ("Интеграция с LMS", "LTI 1.3, SSO, синхронизация оценок", "none"),
        ("Роли и доступ", "студент / преподаватель / админ, журнал", "partial"),
        ("152-ФЗ и ИБ", "обезличивание, хранение в РФ, аудит", "none"),
        ("Сопровождение вуза", "SLA, онбординг, база знаний", "partial"),
        ("Продажи и партнёрства", "пилоты, договоры, white-label", "none"),
    ]
    gap_x, gap_y = Inches(0.22), Inches(0.18)
    cw = (CONTENT_W - 2 * gap_x) / 3
    ch = Inches(1.24)
    top = Inches(1.92)
    for i, (name, desc, mat) in enumerate(cells):
        row, col = divmod(i, 3)
        x = MARGIN + col * (cw + gap_x)
        y = top + row * (ch + gap_y)
        rect(s, x, y, cw, ch, fill=CARD, line=BORDER, radius=0.05)
        text(s, x + Inches(0.22), y + Inches(0.14), cw - Inches(1.55), Inches(0.3),
             [{"t": name, "sz": 12.5, "b": True, "c": INK}])
        label, color = MATURITY[mat]
        chip_w = Inches(0.95)
        rect(s, x + cw - chip_w - Inches(0.16), y + Inches(0.16), chip_w,
             Inches(0.28), fill=color, radius=0.5)
        text(s, x + cw - chip_w - Inches(0.16), y + Inches(0.16), chip_w,
             Inches(0.28), [{"t": label, "sz": 9, "b": True, "c": PAPER,
                             "align": PP_ALIGN.CENTER}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + Inches(0.22), y + Inches(0.52), cw - Inches(0.44), Inches(0.62),
             [{"t": desc, "sz": 10.5, "c": INK_SOFT, "line": 1.2}])

    rect(s, MARGIN, Inches(6.2), CONTENT_W, Inches(0.62), fill=SOFT_BLUE, radius=0.06)
    text(s, MARGIN + Inches(0.24), Inches(6.2), CONTENT_W - Inches(0.48), Inches(0.62),
         [{"t": "Критический разрыв: интеграция с LMS и соответствие 152-ФЗ. "
                "Без них пилот невозможен, поэтому они в первых двух месяцах плана.",
           "sz": 12, "c": ACCENT_DARK, "line": 1.2}], anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide_ai_shift(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 1, ч. 1 · Процессы",
           "Что именно ИИ меняет в учебном процессе", 8)
    rows = [
        ("Темп обучения", "Один темп на поток", "Маршрут под каждого, пересборка после попытки"),
        ("Обратная связь", "Семинар или часы консультаций", "24/7, с опорой на материалы курса"),
        ("Проверка работ", "Преподаватель проверяет всё", "Проверяет только спорное и пограничное"),
        ("Причины отсева", "Видны после сессии", "Прогноз риска в середине модуля"),
    ]
    y = Inches(1.92)
    rh = Inches(0.86)
    for i, (what, before, after) in enumerate(rows):
        yy = y + i * (rh + Inches(0.1))
        rect(s, MARGIN, yy, CONTENT_W, rh, fill=CARD, line=BORDER, radius=0.04)
        text(s, MARGIN + Inches(0.2), yy, Inches(2.0), rh,
             [{"t": what, "sz": 12, "b": True, "c": INK, "line": 1.1}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + Inches(2.3), yy, Inches(4.05), rh,
             [{"t": before, "sz": 11, "c": MUTED, "line": 1.2}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + Inches(6.42), yy, Inches(0.35), rh,
             [{"t": ">", "sz": 14, "b": True, "c": ACCENT, "align": PP_ALIGN.CENTER}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + Inches(6.84), yy, Inches(4.7), rh,
             [{"t": after, "sz": 11, "b": True, "c": ACCENT_DARK, "line": 1.2}],
             anchor=MSO_ANCHOR.MIDDLE)

    text(s, MARGIN, Inches(5.72), Inches(4.0), Inches(0.3),
         [{"t": "Технологический контур MVP", "sz": 11, "b": True, "c": MUTED}])
    stack = [
        ("Клиент", "Web, LTI-модуль в LMS"),
        ("Сервисы", "Python · FastAPI · очередь задач"),
        ("Данные", "PostgreSQL + pgvector, граф навыков"),
        ("ИИ", "LLM API + RAG, кэш, лимиты"),
        ("Инфра", "Docker, мониторинг, логи без ПДн"),
    ]
    gap = Inches(0.14)
    cw = (CONTENT_W - 4 * gap) / 5
    for i, (h, d) in enumerate(stack):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(6.02), cw, Inches(0.82), fill=INK, radius=0.06)
        text(s, x + Inches(0.16), Inches(6.08), cw - Inches(0.32), Inches(0.26),
             [{"t": h, "sz": 10.5, "b": True, "c": MINT_LIGHT}])
        text(s, x + Inches(0.16), Inches(6.34), cw - Inches(0.32), Inches(0.44),
             [{"t": d, "sz": 9.5, "c": LIGHT_MUTED, "line": 1.1}])
    return s


def slide_canvas(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 2 · Бизнес-модель", "Lean Canvas: как продукт создаёт и отдаёт ценность", 9)
    top = Inches(1.88)
    h_top = Inches(3.62)
    gap = Inches(0.1)

    def block(x, y, w, h, title, lines, accent=ACCENT):
        rect(s, x, y, w, h, fill=CARD, line=BORDER, radius=0.03)
        rect(s, x, y, w, Inches(0.3), fill=accent, radius=0.03)
        text(s, x + Inches(0.12), y, w - Inches(0.24), Inches(0.3),
             [{"t": title, "sz": 9.5, "b": True, "c": PAPER}], anchor=MSO_ANCHOR.MIDDLE)
        paras = []
        for line in lines:
            if line.startswith("#"):
                paras.append({"t": line[1:].strip(), "sz": 8.8, "b": True,
                              "c": INK, "line": 1.12, "sb": 3, "sa": 1})
            else:
                paras.append({"t": "• " + line, "sz": 8.8, "c": INK_SOFT,
                              "line": 1.12, "sa": 2})
        text(s, x + Inches(0.12), y + Inches(0.36), w - Inches(0.24), h - Inches(0.42),
             paras)

    c1, c2, c3, c4, c5 = Inches(2.2), Inches(2.1), Inches(2.25), Inches(2.14), Inches(2.6)
    x = MARGIN
    block(x, top, c1, h_top, "ПРОБЛЕМА", [
        "один темп на поток",
        "нет обратной связи 24/7",
        "рутина вместо методики",
        "отсев виден постфактум",
        "#Альтернативы:",
        "курсы, репетиторы, чат-боты",
    ], ROSE)
    x += c1 + gap
    block(x, top, c2, Inches(1.78), "РЕШЕНИЕ", [
        "граф навыков",
        "персональный маршрут",
        "тьютор на RAG",
        "автопроверка + панель",
    ], ACCENT)
    block(x, top + Inches(1.88), c2, Inches(1.74), "КЛЮЧЕВЫЕ МЕТРИКИ", [
        "70% сдачи с 1-й попытки",
        "согласие ≥ 90%",
        "NPS ≥ 45",
    ], ACCENT)
    x += c2 + gap
    block(x, top, c3, h_top, "ЦЕННОСТЬ", [
        "персональный тьютор",
        "только материалы вуза",
        "понятная оценка",
        "меньше рутины",
        "данные для решений",
        "#Не «ещё один чат», а цикл с результатом",
    ], ACCENT_DARK)
    x += c3 + gap
    block(x, top, c4, Inches(1.78), "СКРЫТОЕ ПРЕИМУЩЕСТВО", [
        "свой граф навыков",
        "корпус работ с пилотов",
        "методисты-партнёры",
    ], MINT)
    block(x, top + Inches(1.88), c4, Inches(1.74), "КАНАЛЫ", [
        "пилоты с вузами",
        "конференции",
        "партнёры-интеграторы",
    ], MINT)
    x += c4 + gap
    block(x, top, c5, h_top, "СЕГМЕНТЫ", [
        "вузы с ИТ-направлениями",
        "корпоративные университеты",
        "EdTech под white-label",
        "#Пользователи:",
        "студент — ежедневно",
        "преподаватель — еженедельно",
        "#Ранние последователи:",
        "кафедры ИТ УрФО",
    ], AMBER)

    by = top + h_top + Inches(0.12)
    block(MARGIN, by, Inches(5.74), Inches(1.16), "ИЗДЕРЖКИ", [
        "ФОТ 60% · облако и LLM 15% · лицензии 8%",
        "маркетинг и пилоты 10% · поддержка 7%",
    ], MUTED)
    block(MARGIN + Inches(5.84), by, Inches(5.78), Inches(1.16), "ДОХОДЫ", [
        "подписка 400 ₽/студент/мес · лицензия вуза",
        "внедрение · white-label · настройка RAG",
    ], MUTED)
    return s


def slide_segments(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 2 · Клиенты", "Кому продаём, кто пользуется и чем мы отличаемся", 10)
    rows = [
        ["Сегмент", "Кто это", "Что покупает"],
        ["Основной", "Вузы с ИТ-направлениями, 3–20 тыс. студентов",
         "Качество и удержание контингента"],
        ["Второй", "Корпоративные университеты, учебные центры",
         "Быстрый онбординг и переобучение"],
        ["Третий", "EdTech-платформы", "White-label тьютор под свой продукт"],
    ]
    widths = [Inches(1.45), Inches(3.2), Inches(2.6)]
    table_rows(s, MARGIN, Inches(1.92), widths, rows, Inches(0.62), body_sz=10.8)

    text(s, MARGIN, Inches(4.54), Inches(7.2), Inches(0.28),
         [{"t": "ЧЕМ ОТЛИЧАЕМСЯ ОТ АЛЬТЕРНАТИВ", "sz": 10.5, "b": True, "c": ACCENT}])
    bullets = [
        ("Массовые курсы", "не знают контекст и программу конкретного вуза"),
        ("Репетиторы", "дорого и не масштабируется на поток"),
        ("Чат-боты без методики", "уверенно ошибаются и не объясняют оценку"),
        ("Мы", "граф навыков + RAG по курсу + автопроверка + панель"),
    ]
    for i, (h, d) in enumerate(bullets):
        y = Inches(4.84) + i * Inches(0.5)
        is_us = h == "Мы"
        rect(s, MARGIN, y, Inches(7.2), Inches(0.44),
             fill=SOFT_BLUE if is_us else CARD, line=BORDER, radius=0.05)
        text(s, MARGIN + Inches(0.18), y, Inches(2.2), Inches(0.44),
             [{"t": h, "sz": 10.5, "b": True, "c": ACCENT_DARK if is_us else INK}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + Inches(2.42), y, Inches(4.6), Inches(0.44),
             [{"t": d, "sz": 10, "c": INK_SOFT, "line": 1.1}], anchor=MSO_ANCHOR.MIDDLE)

    rect(s, MARGIN + Inches(7.46), Inches(1.92), Inches(4.16), Inches(2.4),
         fill=INK, radius=0.04)
    text(s, MARGIN + Inches(7.7), Inches(2.08), Inches(3.7), Inches(0.3),
         [{"t": "ГРАНИЦЫ ПРЕДЛОЖЕНИЯ", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    text(s, MARGIN + Inches(7.7), Inches(2.42), Inches(3.7), Inches(1.7),
         [{"t": "Входит в v1", "sz": 12, "b": True, "c": PAPER, "sa": 3},
          {"t": "•  одна дисциплина и русский язык", "sz": 10.5, "c": LIGHT_MUTED,
           "line": 1.2, "sa": 2},
          {"t": "•  веб-кабинет и панель преподавателя", "sz": 10.5,
           "c": LIGHT_MUTED, "line": 1.2, "sa": 2},
          {"t": "•  автопроверка кода и коротких ответов", "sz": 10.5,
           "c": LIGHT_MUTED, "line": 1.2, "sa": 10},
          {"t": "Не входит", "sz": 12, "b": True, "c": PAPER, "sa": 3},
          {"t": "•  своя LLM и мобильное приложение", "sz": 10.5, "c": LIGHT_MUTED,
           "line": 1.2, "sa": 2},
          {"t": "•  замена аттестации без преподавателя", "sz": 10.5,
           "c": LIGHT_MUTED, "line": 1.2}])

    rect(s, MARGIN + Inches(7.46), Inches(4.46), Inches(4.16), Inches(2.32),
         fill=CARD, line=BORDER, radius=0.04)
    text(s, MARGIN + Inches(7.7), Inches(4.6), Inches(3.7), Inches(0.28),
         [{"t": "ПИЛОТ: КАК ПРОВЕРЯЕМ", "sz": 10, "b": True, "c": ACCENT}])
    text(s, MARGIN + Inches(7.7), Inches(4.92), Inches(3.7), Inches(1.75),
         [{"t": "1 дисциплина · 1 семестр", "sz": 10.8, "c": INK_SOFT, "sa": 3},
          {"t": "200 студентов + 100 в контроле", "sz": 10.8, "c": INK_SOFT, "sa": 3},
          {"t": "метрики: сдача, отсев, NPS", "sz": 10.8, "c": INK_SOFT, "sa": 3},
          {"t": "решение go/no-go через 6 месяцев", "sz": 10.8, "c": INK_SOFT,
           "sa": 8},
          {"t": "Контент и рубрики готовит кафедра — без этого пилот не стартует.",
           "sz": 9.8, "c": MUTED, "line": 1.2}])
    return s


def slide_revenue(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 2 · Деньги", "Потоки дохода и структура издержек", 11)
    rows = [
        ["Поток", "Модель", "Ориентир"],
        ["Подписка SaaS", "за активного студента в месяц", "400 ₽ / мес"],
        ["Лицензия на вуз", "фиксированная годовая", "от 1,5 млн ₽"],
        ["Внедрение и интеграция", "разовый проект", "300–600 тыс. ₽"],
        ["White-label", "лицензия + доля выручки", "20–25%"],
        ["Настройка RAG-базы", "услуга за курс", "150 тыс. ₽"],
    ]
    widths = [Inches(2.5), Inches(3.3), Inches(1.65)]
    table_rows(s, MARGIN, Inches(1.92), widths, rows, Inches(0.55), body_sz=10.5)

    text(s, MARGIN, Inches(5.35), Inches(7.45), Inches(0.3),
         [{"t": "ВЫРУЧКА С ОДНОГО ВУЗА: 10,8 МЛН ₽ В ГОД", "sz": 10.5, "b": True,
           "c": MINT}])
    text(s, MARGIN, Inches(5.66), Inches(7.45), Inches(0.9),
         [{"t": "3 000 активных студентов × 400 ₽ × 9 учебных месяцев. "
                "Переменные затраты — 400 ₽ на студента в год, вклад вуза — 9,6 млн ₽.",
           "sz": 11.5, "c": INK_SOFT, "line": 1.25}])

    # Правая колонка: структура издержек
    text(s, MARGIN + Inches(7.9), Inches(1.92), Inches(3.7), Inches(0.3),
         [{"t": "СТРУКТУРА ИЗДЕРЖЕК, 29 МЛН ₽/ГОД", "sz": 10.5, "b": True, "c": ACCENT}])
    costs = [
        ("ФОТ команды (8 чел.)", 60, "19,2 млн ₽"),
        ("Облако и инференс", 15, "2,4 млн ₽"),
        ("Маркетинг и пилоты", 14, "4,0 млн ₽"),
        ("Юристы, аудит, админ", 6, "1,8 млн ₽"),
        ("Резерв", 5, "1,6 млн ₽"),
    ]
    bar_max = Inches(2.6)
    for i, (label, pct, money) in enumerate(costs):
        y = Inches(2.34) + i * Inches(0.82)
        text(s, MARGIN + Inches(7.9), y, Inches(2.7), Inches(0.26),
             [{"t": label, "sz": 10, "c": INK}])
        text(s, MARGIN + Inches(10.6), y, Inches(1.0), Inches(0.26),
             [{"t": money, "sz": 10, "b": True, "c": INK, "align": PP_ALIGN.RIGHT}])
        rect(s, MARGIN + Inches(7.9), y + Inches(0.3), bar_max, Inches(0.14),
             fill=TRACK, radius=0.5)
        rect(s, MARGIN + Inches(7.9), y + Inches(0.3), int(bar_max * pct / 100),
             Inches(0.14), fill=ACCENT if i else ACCENT_DARK, radius=0.5)

    rect(s, MARGIN + Inches(7.9), Inches(6.42), Inches(3.7), Inches(0.42),
         fill=SOFT_BLUE, radius=0.05)
    text(s, MARGIN + Inches(8.04), Inches(6.42), Inches(3.4), Inches(0.42),
         [{"t": "Валовая маржа ≈ 89% на подписке", "sz": 10.5, "b": True,
           "c": ACCENT_DARK}], anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide_unit(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 2 · Экономика", "Unit-экономика и точка безубыточности", 12)
    kpis = [
        ("3 600 ₽", "выручка\nна студента в год"),
        ("400 ₽", "переменные\nзатраты в год"),
        ("89%", "валовая маржа\nна подписке"),
        ("3,1 вуза", "точка\nбезубыточности"),
    ]
    gap = Inches(0.2)
    cw = (CONTENT_W - 3 * gap) / 4
    for i, (value, label) in enumerate(kpis):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(1.9), cw, Inches(1.28), fill=CARD, line=BORDER, radius=0.05)
        text(s, x + Inches(0.2), Inches(2.0), cw - Inches(0.4), Inches(0.5),
             [{"t": value, "sz": 27, "b": True, "c": ACCENT}])
        text(s, x + Inches(0.2), Inches(2.55), cw - Inches(0.4), Inches(0.55),
             [{"t": label, "sz": 10, "c": MUTED, "line": 1.15}])

    text(s, MARGIN, Inches(3.4), Inches(7.3), Inches(0.3),
         [{"t": "СЦЕНАРИЙ ПО ЧИСЛУ ВУЗОВ (ПОСТОЯННЫЕ 32 МЛН ₽)", "sz": 10.5,
           "b": True, "c": ACCENT}])
    rows = [
        ["Вузов", "Выручка", "Вклад", "Результат"],
        ["3", "32,4 млн ₽", "28,8 млн ₽", "−3,2 млн ₽"],
        ["4", "43,2 млн ₽", "38,4 млн ₽", "+6,4 млн ₽"],
        ["6", "64,8 млн ₽", "57,6 млн ₽", "+25,6 млн ₽"],
        ["10", "108,0 млн ₽", "96,0 млн ₽", "+64,0 млн ₽"],
    ]
    widths = [Inches(1.15), Inches(2.05), Inches(2.05), Inches(2.0)]
    table_rows(s, MARGIN, Inches(3.74), widths, rows, Inches(0.46), body_sz=11)

    rect(s, MARGIN + Inches(7.62), Inches(3.4), Inches(4.0), Inches(2.5),
         fill=INK, radius=0.04)
    text(s, MARGIN + Inches(7.86), Inches(3.56), Inches(3.5), Inches(0.3),
         [{"t": "ВОРОНКА ОДНОГО ВУЗА", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    funnel = [
        ("CAC вуза", "150 тыс. ₽"),
        ("Вклад в месяц", "800 тыс. ₽"),
        ("Окупаемость CAC", "< 1 месяца"),
        ("LTV по вкладу (3 года)", "28,8 млн ₽"),
        ("LTV / CAC", "≈ 192"),
    ]
    for i, (k, v) in enumerate(funnel):
        y = Inches(3.94) + i * Inches(0.38)
        text(s, MARGIN + Inches(7.86), y, Inches(2.2), Inches(0.3),
             [{"t": k, "sz": 10, "c": LIGHT_MUTED}])
        text(s, MARGIN + Inches(9.9), y, Inches(1.5), Inches(0.3),
             [{"t": v, "sz": 10, "b": True, "c": PAPER, "align": PP_ALIGN.RIGHT}])

    footer_note(s, "Модель на допущениях: цена, норма запросов и отток проверяются "
                   "на пилоте. Узкое место — цикл продаж и доверие к проверке, "
                   "а не экономика сделки.", y=Inches(6.44))
    return s
