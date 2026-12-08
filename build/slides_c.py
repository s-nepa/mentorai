"""Слайды 13–18: паспорт, план, команда, риски, метрики, финал."""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deck_kit import (ACCENT, ACCENT_DARK, AMBER, BORDER, BORDER_DARK, CARD,
                      CONTENT_W, INK, INK_SOFT, LIGHT, LIGHT_MUTED, MARGIN, MINT,
                      MINT_LIGHT, MUTED, NAVY, NAVY_SOFT, PAPER, ROSE, SOFT_BLUE, W,
                      footer_note, header, rect, table_rows, text)


def slide_charter(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 3 · Устав проекта", "Паспорт проекта: рамки, бюджет и приёмка", 13)
    fields = [
        ("Заказчик", "Вуз-партнёр, пилот — УрФУ"),
        ("Период", "01.2027 — 12.2028"),
        ("Команда", "8 человек, 3 инженера"),
        ("Бюджет MVP", "18 млн ₽ на 6 месяцев"),
        ("Модель", "B2B2C, подписка за студента"),
        ("Статус", "Инициация, готовность к пилоту"),
    ]
    for i, (k, v) in enumerate(fields):
        y = Inches(1.9) + i * Inches(0.66)
        rect(s, MARGIN, y, Inches(4.1), Inches(0.56), fill=CARD, line=BORDER, radius=0.04)
        text(s, MARGIN + Inches(0.16), y, Inches(1.35), Inches(0.56),
             [{"t": k, "sz": 9.5, "b": True, "c": MUTED}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + Inches(1.5), y, Inches(2.45), Inches(0.56),
             [{"t": v, "sz": 10.5, "b": True, "c": INK}], anchor=MSO_ANCHOR.MIDDLE)

    x2 = MARGIN + Inches(4.36)
    w2 = Inches(3.6)
    rect(s, x2, Inches(1.9), w2, Inches(2.16), fill=CARD, line=MINT, line_w=1.5, radius=0.04)
    text(s, x2 + Inches(0.2), Inches(2.0), w2 - Inches(0.4), Inches(0.3),
         [{"t": "ВХОДИТ В ОБЪЁМ (v1)", "sz": 10.5, "b": True, "c": MINT}])
    text(s, x2 + Inches(0.2), Inches(2.34), w2 - Inches(0.4), Inches(1.6),
         [{"t": "•  кабинет студента и панель преподавателя", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  автопроверка кода и коротких ответов", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  RAG по материалам одной дисциплины", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  интеграция LTI/SSO и синхронизация оценок", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2}])

    rect(s, x2, Inches(4.2), w2, Inches(2.12), fill=CARD, line=ROSE, line_w=1.5,
         radius=0.04)
    text(s, x2 + Inches(0.2), Inches(4.3), w2 - Inches(0.4), Inches(0.3),
         [{"t": "НЕ ВХОДИТ", "sz": 10.5, "b": True, "c": ROSE}])
    text(s, x2 + Inches(0.2), Inches(4.64), w2 - Inches(0.4), Inches(1.55),
         [{"t": "•  собственная фундаментальная LLM", "sz": 10.3, "c": INK_SOFT,
           "line": 1.2, "sa": 3},
          {"t": "•  мобильное приложение в первой версии", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  выставление итоговой оценки без преподавателя", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  дисциплины вне согласованного перечня", "sz": 10.3,
           "c": INK_SOFT, "line": 1.2}])

    x3 = MARGIN + Inches(8.2)
    w3 = Inches(3.42)
    rect(s, x3, Inches(1.9), w3, Inches(4.42), fill=INK, radius=0.04)
    text(s, x3 + Inches(0.24), Inches(2.04), w3 - Inches(0.48), Inches(0.3),
         [{"t": "ОПРЕДЕЛЕНИЕ ГОТОВНОСТИ (DoD)", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    dod = [
        "KR1–KR5 подтверждены на когорте 200+",
        "согласие автопроверки ≥ 90%",
        "апелляций ≤ 5% от проверок",
        "интеграция прошла приёмку вуза",
        "аудит ИБ и документы по ПДн",
        "экономия времени ≥ 40%",
    ]
    text(s, x3 + Inches(0.24), Inches(2.4), w3 - Inches(0.48), Inches(3.7),
         [{"t": str(i + 1) + ".  " + item, "sz": 10.5, "c": LIGHT, "line": 1.25,
           "sa": 8} for i, item in enumerate(dod)])
    return s


def slide_plan(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 3 · План", "Шесть месяцев до MVP и три реперные точки", 14)
    stages = [
        ("Янв", "Инициация", "устав, требования, выбор LLM"),
        ("Фев", "Ядро методики", "граф навыков, диагностика"),
        ("Фев–Мар", "Контент и RAG", "аудит материалов, индексация"),
        ("Мар", "Автопроверка", "рубрики, проверка кода"),
        ("Мар–Апр", "Кабинеты", "студент и преподаватель"),
        ("Апр", "Интеграция", "LTI 1.3, SSO, оценки"),
        ("Май–Июн", "Пилот", "200 студентов, A/B, метрики"),
    ]
    n = len(stages)
    gap = Inches(0.1)
    cw = (CONTENT_W - (n - 1) * gap) / n
    line_y = Inches(2.62)
    rect(s, MARGIN, line_y, CONTENT_W, Inches(0.04), fill=BORDER, shape=MSO_SHAPE.RECTANGLE)
    for i, (month, name, desc) in enumerate(stages):
        x = MARGIN + i * (cw + gap)
        done = i < 2
        color = ACCENT if done else (MINT if i == n - 1 else BORDER_DARK)
        rect(s, x + cw / 2 - Inches(0.09), line_y - Inches(0.06), Inches(0.18),
             Inches(0.18), fill=color, radius=0.5)
        text(s, x, Inches(1.94), cw, Inches(0.26),
             [{"t": month, "sz": 9.5, "b": True, "c": MUTED, "align": PP_ALIGN.CENTER}])
        rect(s, x, Inches(2.86), cw, Inches(1.5), fill=CARD, line=BORDER, radius=0.05)
        text(s, x + Inches(0.12), Inches(2.96), cw - Inches(0.24), Inches(0.5),
             [{"t": name, "sz": 11, "b": True, "c": INK, "line": 1.05}])
        text(s, x + Inches(0.12), Inches(3.5), cw - Inches(0.24), Inches(0.8),
             [{"t": desc, "sz": 9.3, "c": INK_SOFT, "line": 1.15}])

    rows = [
        ["Веха", "Дата", "Критерий прохождения"],
        ["M0. Устав и требования согласованы", "31.01.2027",
         "Подписи заказчика и владельца продукта"],
        ["M1. MVP на одной дисциплине", "30.06.2027",
         "Демо, 50 студентов, метрики собраны"],
        ["M2. Пилот в трёх вузах", "31.12.2027", "3 контракта, 3 000 активных студентов"],
        ["M3. Масштабирование", "31.12.2028", "10 вузов, положительная маржа"],
    ]
    widths = [Inches(4.35), Inches(1.55), Inches(5.75)]
    table_rows(s, MARGIN, Inches(4.5), widths, rows, Inches(0.42), body_sz=10.5)

    footer_note(s, "Трудозатраты MVP — 76 человеко-недель при доступных ~75: "
                   "план реалистичен, но без крупного запаса, поэтому резерв "
                   "вынесен в риск-план.", y=Inches(6.68))
    return s


def slide_team(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 3 · Команда", "Восемь ролей, у каждой — измеримый результат", 15)
    roles = [
        ("Product owner", "1,0", "ценность, приоритеты, метрики"),
        ("Project manager", "1,0", "план, риски, коммуникации с вузом"),
        ("ML-инженер", "2,0", "RAG, маршрутизация, автопроверка"),
        ("Backend", "1,0", "API, данные, интеграция LMS"),
        ("Frontend", "1,0", "кабинет студента и панель"),
        ("Методист", "1,0", "граф навыков, рубрики, контент"),
        ("UX/UI", "0,5", "сценарии, прототипы, доступность"),
        ("DevOps / ИБ", "0,5", "инфраструктура, ПДн, аудит"),
    ]
    gap = Inches(0.16)
    cw = (CONTENT_W - 3 * gap) / 4
    for i, (role, fte, duty) in enumerate(roles):
        row, col = divmod(i, 4)
        x = MARGIN + col * (cw + gap)
        y = Inches(1.92) + row * Inches(1.42)
        rect(s, x, y, cw, Inches(1.26), fill=CARD, line=BORDER, radius=0.05)
        rect(s, x, y, Inches(0.05), Inches(1.26), fill=ACCENT if row == 0 else MINT,
             shape=MSO_SHAPE.RECTANGLE)
        text(s, x + Inches(0.2), y + Inches(0.12), cw - Inches(0.9), Inches(0.3),
             [{"t": role, "sz": 12.5, "b": True, "c": INK}])
        text(s, x + cw - Inches(0.72), y + Inches(0.14), Inches(0.56), Inches(0.26),
             [{"t": fte, "sz": 10.5, "b": True, "c": ACCENT, "align": PP_ALIGN.RIGHT}])
        text(s, x + Inches(0.2), y + Inches(0.5), cw - Inches(0.4), Inches(0.64),
             [{"t": duty, "sz": 10, "c": INK_SOFT, "line": 1.2}])

    rect(s, MARGIN, Inches(4.9), Inches(7.3), Inches(1.55), fill=CARD, line=BORDER,
         radius=0.04)
    text(s, MARGIN + Inches(0.22), Inches(5.0), Inches(6.9), Inches(0.3),
         [{"t": "ПРАВИЛА РАБОТЫ", "sz": 10.5, "b": True, "c": ACCENT}])
    text(s, MARGIN + Inches(0.22), Inches(5.32), Inches(6.9), Inches(1.05),
         [{"t": "•  демо каждую пятницу, перенос задач решается на демо", "sz": 10.4,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  задача не больше трёх дней, изменение скоупа — через устав", "sz": 10.4,
           "c": INK_SOFT, "line": 1.2, "sa": 3},
          {"t": "•  данные студентов — только обезличенные, даже на стендах", "sz": 10.4,
           "c": INK_SOFT, "line": 1.2}])

    rect(s, MARGIN + Inches(7.54), Inches(4.9), Inches(4.08), Inches(1.55), fill=INK,
         radius=0.04)
    text(s, MARGIN + Inches(7.76), Inches(5.0), Inches(3.7), Inches(0.3),
         [{"t": "RACI В ОДНОЙ СТРОКЕ", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    text(s, MARGIN + Inches(7.76), Inches(5.32), Inches(3.7), Inches(1.05),
         [{"t": "PO отвечает за ценность и метрики, PM — за срок и риски, "
                "методист — за корректность содержания, SEC — за допуск к данным.",
           "sz": 10.4, "c": LIGHT, "line": 1.25}])
    return s


def slide_risks(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 3 · Риски", "Пять рисков, которые могут сломать пилот", 16)
    rows = [
        ["Риск", "В", "Вл", "Приоритет", "Мера"],
        ["R1. Галлюцинации тьютора", "4", "5", "20", "RAG, цитаты, режим «не знаю»"],
        ["R4. Сопротивление преподавателей", "4", "4", "16", "Вовлечь в рубрики, показать экономию"],
        ["R6. Плохой исходный контент", "4", "4", "16", "Аудит и чек-лист до индексации"],
        ["R2. Автопроверка расходится с экспертом", "3", "5", "15",
         "Калибровка на 300 работах, апелляции"],
        ["R3. Нарушение 152-ФЗ", "2", "5", "10", "Хранение в РФ, обезличивание, аудит"],
    ]
    widths = [Inches(3.75), Inches(0.5), Inches(0.5), Inches(1.15), Inches(5.75)]
    table_rows(s, MARGIN, Inches(1.92), widths, rows, Inches(0.5), body_sz=10.3)

    rect(s, MARGIN, Inches(5.18), CONTENT_W, Inches(1.35), fill=SOFT_BLUE, radius=0.05)
    text(s, MARGIN + Inches(0.26), Inches(5.3), Inches(4.2), Inches(0.3),
         [{"t": "ЧТО ДЕЛАЕМ В ПЕРВУЮ ОЧЕРЕДЬ", "sz": 10.5, "b": True, "c": ACCENT_DARK}])
    acts = [
        ("До пилота", "тест-сет 200 вопросов: ответ без источника ≤ 2%"),
        ("До пилота", "3 воркшопа с кафедрой, рубрики пишут преподаватели"),
        ("До индексации", "чек-лист из 12 пунктов и аудит каждого модуля"),
    ]
    for i, (when, what) in enumerate(acts):
        x = MARGIN + Inches(0.26) + i * Inches(3.9)
        text(s, x, Inches(5.68), Inches(3.6), Inches(0.26),
             [{"t": when, "sz": 9.5, "b": True, "c": MUTED}])
        text(s, x, Inches(5.94), Inches(3.6), Inches(0.5),
             [{"t": what, "sz": 10.3, "c": INK, "line": 1.2}])
    footer_note(s, "Риск закрывается только доказательством: тестом, метрикой "
                   "или подписанным документом.", y=Inches(6.62))
    return s


def slide_metrics(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 3 · Приёмка", "Метрики, по которым проект принимают или нет", 17)
    rows = [
        ["Уровень", "Метрика", "База", "Цель"],
        ["Вуз", "Доля сдачи модуля с 1-й попытки", "55%", "70%"],
        ["Вуз", "Отсев / не сдали по дисциплине", "100%", "−20%"],
        ["Вуз", "Время преподавателя на проверку", "100%", "−40%"],
        ["Продукт", "NPS студентов / WAU к MAU", "—", "45 / 60%"],
        ["Модель", "Согласие автопроверки с экспертом", "—", "≥ 90%"],
        ["Модель", "Ответы без опоры на источник", "—", "≤ 2%"],
    ]
    widths = [Inches(1.2), Inches(3.95), Inches(1.05), Inches(1.3)]
    table_rows(s, MARGIN, Inches(1.92), widths, rows, Inches(0.5), body_sz=10.5)

    rect(s, MARGIN + Inches(7.9), Inches(1.92), Inches(3.78), Inches(3.5), fill=INK,
         radius=0.04)
    text(s, MARGIN + Inches(8.12), Inches(2.06), Inches(3.3), Inches(0.3),
         [{"t": "GO / NO-GO ЧЕРЕЗ 6 МЕСЯЦЕВ", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    text(s, MARGIN + Inches(8.12), Inches(2.42), Inches(3.3), Inches(3.1),
         [{"t": "Все 6 условий — масштабируем", "sz": 11, "b": True, "c": PAPER, "sa": 4},
          {"t": "3–5 условий — второй пилот с доработками", "sz": 11, "b": True,
           "c": PAPER, "sa": 4},
          {"t": "меньше 3 — пересмотр гипотезы, а не «ещё семестр»", "sz": 11,
           "b": True, "c": PAPER, "sa": 10},
          {"t": "Сравнение только с контрольной группой: другие преподаватели, "
                "сложность и отбор искажают эффект.", "sz": 10, "c": LIGHT_MUTED,
           "line": 1.25}])

    rect(s, MARGIN, Inches(5.86), Inches(7.5), Inches(0.72), fill=CARD, line=BORDER,
         radius=0.05)
    text(s, MARGIN + Inches(0.22), Inches(5.86), Inches(7.1), Inches(0.72),
         [{"t": "Дашборд на защите: 5 метрик «база → цель», статус пилота, "
                "топ-3 риска, расход бюджета. Остальное — в приложении.",
           "sz": 10.8, "c": INK_SOFT, "line": 1.2}], anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide_final(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, Inches(7.5), fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
    rect(s, Inches(-1.6), Inches(4.2), Inches(4.6), Inches(4.6), fill=NAVY_SOFT,
         shape=MSO_SHAPE.OVAL)
    rect(s, MARGIN, Inches(0.92), Inches(0.1), Inches(1.1), fill=ACCENT,
         shape=MSO_SHAPE.RECTANGLE)
    text(s, MARGIN + Inches(0.32), Inches(0.9), Inches(8.4), Inches(0.3),
         [{"t": "ЧТО ДАЛЬШЕ", "sz": 11, "b": True, "c": LIGHT}])
    text(s, MARGIN + Inches(0.32), Inches(1.2), Inches(9.6), Inches(0.9),
         [{"t": "MentorAI: от прототипа к пилоту", "sz": 32, "b": True, "c": PAPER}])

    steps = [
        ("01", "Проверить методику", "Собрать граф навыков дисциплины с методистом "
                                     "и прогнать на реальной группе"),
        ("02", "Подключить RAG и LLM", "Индексация материалов курса, тест-сет "
                                       "на 200 вопросов, режим «не знаю»"),
        ("03", "Пилот и метрики", "200 студентов, контрольная группа, "
                                  "отчёт и решение go/no-go"),
    ]
    gap = Inches(0.22)
    cw = (CONTENT_W - 2 * gap) / 3
    for i, (num, head, desc) in enumerate(steps):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(2.5), cw, Inches(1.72), fill=NAVY_SOFT, radius=0.05)
        text(s, x + Inches(0.24), Inches(2.62), Inches(0.6), Inches(0.3),
             [{"t": num, "sz": 12, "b": True, "c": MINT_LIGHT}])
        text(s, x + Inches(0.24), Inches(2.94), cw - Inches(0.48), Inches(0.34),
             [{"t": head, "sz": 13, "b": True, "c": PAPER}])
        text(s, x + Inches(0.24), Inches(3.32), cw - Inches(0.48), Inches(0.8),
             [{"t": desc, "sz": 10.4, "c": LIGHT_MUTED, "line": 1.2}])

    rect(s, MARGIN, Inches(4.58), CONTENT_W, Inches(1.05), fill=ACCENT_DARK, radius=0.05)
    text(s, MARGIN + Inches(0.3), Inches(4.66), Inches(5.2), Inches(0.28),
         [{"t": "РЕПОЗИТОРИЙ ПРОЕКТА", "sz": 9.5, "b": True, "c": LIGHT}])
    text(s, MARGIN + Inches(0.3), Inches(4.94), Inches(10.9), Inches(0.6),
         [{"t": "github.com/username/mentorai  ·  прототип: python -m tutor.cli",
           "sz": 17, "b": True, "c": PAPER}])

    text(s, MARGIN, Inches(5.94), Inches(7.6), Inches(0.5),
         [{"t": "Спасибо за внимание. Готов ответить на вопросы по методике, "
                "экономике и плану.", "sz": 12.5, "c": LIGHT}])
    text(s, W - MARGIN - Inches(3.2), Inches(5.94), Inches(3.2), Inches(0.5),
         [{"t": "MentorAI · декабрь 2026", "sz": 11, "c": LIGHT_MUTED,
           "align": PP_ALIGN.RIGHT}])
    return s
