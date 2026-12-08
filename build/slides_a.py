"""Слайды 1–6: титул, проблема, решение, ценность, SMARTER, OKR."""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deck_kit import (ACCENT, ACCENT_DARK, AMBER, BORDER, BORDER_DARK, CARD,
                      CONTENT_W, INK, INK_SOFT, LIGHT, LIGHT_MUTED, MARGIN, MINT,
                      MINT_LIGHT, MUTED, NAVY, NAVY_SOFT, PAPER, SOFT_BLUE, W,
                      footer_note, header, rect, table_rows, text)


def slide_title(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, Inches(7.5), fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
    rect(s, Inches(9.4), Inches(-1.4), Inches(5.6), Inches(5.6), fill=NAVY_SOFT,
         shape=MSO_SHAPE.OVAL)
    rect(s, Inches(11.2), Inches(4.6), Inches(3.2), Inches(3.2), fill=ACCENT_DARK,
         shape=MSO_SHAPE.OVAL)
    rect(s, MARGIN, Inches(1.05), Inches(0.1), Inches(1.55), fill=ACCENT,
         shape=MSO_SHAPE.RECTANGLE)

    text(s, MARGIN + Inches(0.32), Inches(1.02), Inches(8.6), Inches(0.34),
         [{"t": "СРС 1–3 · ИТОГОВАЯ ПРЕЗЕНТАЦИЯ К ЗАЩИТЕ", "sz": 12, "b": True,
           "c": LIGHT}])
    text(s, MARGIN + Inches(0.32), Inches(1.38), Inches(8.8), Inches(1.3),
         [{"t": "MentorAI", "sz": 58, "b": True, "c": PAPER}])
    text(s, MARGIN + Inches(0.32), Inches(2.6), Inches(8.6), Inches(1.0),
         [{"t": "Платформа цифрового обучения с AI-тьютором", "sz": 25,
           "c": LIGHT, "line": 1.15}])
    text(s, MARGIN + Inches(0.32), Inches(3.55), Inches(7.9), Inches(0.9),
         [{"t": "Персональная траектория, объяснения по материалам курса "
                "и автопроверка с панелью преподавателя",
           "sz": 14.5, "c": LIGHT_MUTED, "line": 1.3}])

    pills = ["SMARTER", "Lean Canvas", "Паспорт проекта", "План и роли", "Риски", "Экономика"]
    x = MARGIN + Inches(0.32)
    for label in pills:
        w = Inches(0.55 + 0.105 * len(label))
        rect(s, x, Inches(4.62), w, Inches(0.4), fill=NAVY_SOFT, line=BORDER_DARK,
             line_w=1, radius=0.5)
        text(s, x, Inches(4.62), w, Inches(0.4),
             [{"t": label, "sz": 11, "c": LIGHT, "align": PP_ALIGN.CENTER}],
             anchor=MSO_ANCHOR.MIDDLE)
        x += w + Inches(0.14)

    text(s, MARGIN + Inches(0.32), Inches(5.62), Inches(8.0), Inches(0.9),
         [{"t": "Тема 9 · Персонализированная платформа цифрового обучения "
                "с AI-тьютором", "sz": 12, "c": LIGHT_MUTED, "sa": 4},
          {"t": "УрФУ, УНЦ ИИ · 09.03.01 / 09.03.04 · 1 курс · декабрь 2026",
           "sz": 12, "c": LIGHT_MUTED}])
    return s


def slide_problem(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "Проблема", "Студент не понимает, где именно застрял — и уходит", 2)
    cards = [
        ("Один темп на поток", "Сильные скучают, отстающие копят пробелы: "
                               "у всех один и тот же список заданий.", "55%",
         "сдают модуль с 1-й попытки"),
        ("Обратной связи нет 24/7", "Вопрос возникает вечером, ответ — "
                                    "на семинаре через неделю. Ошибка закрепляется.",
         "1 нед", "средняя задержка разбора"),
        ("Рутина вместо методики", "Преподаватель проверяет однотипные работы "
                                   "вместо того, чтобы улучшать курс.", "≈40%",
         "времени на проверку"),
        ("Отсев виден постфактум", "Причины ухода понятны после сессии, "
                                   "когда менять что-то уже поздно.", "0",
         "ранних сигналов риска"),
    ]
    gap = Inches(0.22)
    cw = (CONTENT_W - 3 * gap) / 4
    for i, (title, body, big, cap) in enumerate(cards):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(1.95), cw, Inches(3.5), fill=CARD, line=BORDER, radius=0.04)
        rect(s, x, Inches(1.95), Inches(0.055), Inches(3.5), fill=ACCENT,
             shape=MSO_SHAPE.RECTANGLE)
        text(s, x + Inches(0.26), Inches(2.14), cw - Inches(0.45), Inches(0.75),
             [{"t": title, "sz": 14.5, "b": True, "c": INK, "line": 1.05}])
        text(s, x + Inches(0.26), Inches(2.92), cw - Inches(0.45), Inches(1.25),
             [{"t": body, "sz": 11.8, "c": INK_SOFT, "line": 1.28}])
        text(s, x + Inches(0.26), Inches(4.3), cw - Inches(0.45), Inches(0.5),
             [{"t": big, "sz": 26, "b": True, "c": ACCENT}])
        text(s, x + Inches(0.26), Inches(4.85), cw - Inches(0.45), Inches(0.5),
             [{"t": cap, "sz": 10.5, "c": MUTED, "line": 1.1}])

    rect(s, MARGIN, Inches(5.72), CONTENT_W, Inches(0.92), fill=SOFT_BLUE, radius=0.05)
    text(s, MARGIN + Inches(0.28), Inches(5.72), CONTENT_W - Inches(0.56), Inches(0.92),
         [{"t": "Цена проблемы: пересдачи, отток контингента, выгорание "
                "преподавателей и потеря качества подготовки — всё это "
                "измеримо в KPI вуза.", "sz": 13, "c": ACCENT_DARK, "line": 1.25}],
         anchor=MSO_ANCHOR.MIDDLE)
    return s


def slide_solution(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "Решение", "Не чат с ИИ, а цикл обучения с проверяемым результатом", 3)
    steps = [
        ("1", "Диагностика", "15–20 минут: граф навыков показывает реальные пробелы"),
        ("2", "Маршрут", "Под цель и доступное время, с учётом пререквизитов"),
        ("3", "Тьютор", "Объясняет по материалам курса и ссылается на источник"),
        ("4", "Автопроверка", "Тесты и рубрики; спорное уходит преподавателю"),
        ("5", "Панель", "Тепловая карта навыков, риск отсева, очередь проверки"),
    ]
    n = len(steps)
    gap = Inches(0.16)
    cw = (CONTENT_W - (n - 1) * gap) / n
    for i, (num, name, desc) in enumerate(steps):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(1.95), cw, Inches(2.5), fill=CARD, line=BORDER, radius=0.05)
        rect(s, x + Inches(0.2), Inches(2.12), Inches(0.5), Inches(0.5),
             fill=ACCENT, radius=0.5)
        text(s, x + Inches(0.2), Inches(2.12), Inches(0.5), Inches(0.5),
             [{"t": num, "sz": 16, "b": True, "c": PAPER, "align": PP_ALIGN.CENTER}],
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + Inches(0.2), Inches(2.72), cw - Inches(0.4), Inches(0.35),
             [{"t": name, "sz": 14, "b": True, "c": INK}])
        text(s, x + Inches(0.2), Inches(3.08), cw - Inches(0.4), Inches(1.2),
             [{"t": desc, "sz": 11.5, "c": INK_SOFT, "line": 1.25}])
        if i < n - 1:
            text(s, x + cw - Inches(0.06), Inches(2.9), Inches(0.2), Inches(0.3),
                 [{"t": ">", "sz": 18, "b": True, "c": BORDER_DARK}])

    rect(s, MARGIN, Inches(4.68), CONTENT_W, Inches(1.62), fill=INK, radius=0.04)
    text(s, MARGIN + Inches(0.3), Inches(4.82), Inches(4.6), Inches(0.35),
         [{"t": "Три опоры продукта", "sz": 13, "b": True, "c": PAPER}])
    items = [
        ("Граф навыков", "маршрут строится по пререквизитам, а не по оглавлению"),
        ("RAG по курсу", "ответ только со ссылкой на материал, иначе «не знаю»"),
        ("Human-in-the-loop", "преподаватель решает спорное, ИИ не ставит итог"),
    ]
    cw2 = (CONTENT_W - Inches(0.6) - Inches(0.36)) / 3
    for i, (h, d) in enumerate(items):
        x = MARGIN + Inches(0.3) + i * (cw2 + Inches(0.18))
        rect(s, x, Inches(5.22), cw2, Inches(0.94), fill=NAVY_SOFT, radius=0.06)
        text(s, x + Inches(0.18), Inches(5.3), cw2 - Inches(0.36), Inches(0.3),
             [{"t": h, "sz": 12, "b": True, "c": MINT_LIGHT}])
        text(s, x + Inches(0.18), Inches(5.6), cw2 - Inches(0.36), Inches(0.5),
             [{"t": d, "sz": 10.5, "c": LIGHT_MUTED, "line": 1.15}])
    return s


def slide_value(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "Ценностное предложение",
           "Три стороны получают разный, но измеримый результат", 4)
    cols = [
        ("Студент", "«Не тону в материале»",
         ["Вижу, что именно не понял", "Ровно тот объём практики, который нужен",
          "Помощь в момент, когда застрял", "Понятно, за что снижена оценка"], ACCENT),
        ("Преподаватель", "«Вижу, где застрял поток»",
         ["Тепловая карта навыков группы", "Очередь работ, где нужен человек",
          "Меньше однотипной проверки", "Материалы правятся по данным"], MINT),
        ("Вуз", "«Качество и удержание измеримы»",
         ["Сквозная аналитика по дисциплине", "Снижение отсева и пересдач",
          "Соответствие 152-ФЗ и регламентам", "Встраивание в существующую LMS"], AMBER),
    ]
    gap = Inches(0.24)
    cw = (CONTENT_W - 2 * gap) / 3
    for i, (who, quote, bullets, color) in enumerate(cols):
        x = MARGIN + i * (cw + gap)
        rect(s, x, Inches(1.92), cw, Inches(4.42), fill=CARD, line=BORDER, radius=0.04)
        rect(s, x, Inches(1.92), cw, Inches(0.9), fill=color, radius=0.05)
        text(s, x + Inches(0.24), Inches(1.92), cw - Inches(0.48), Inches(0.9),
             [{"t": who, "sz": 17, "b": True, "c": PAPER}], anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + Inches(0.24), Inches(3.02), cw - Inches(0.48), Inches(0.62),
             [{"t": quote, "sz": 13.5, "b": True, "c": INK, "i": True, "line": 1.15}])
        paras = [{"t": "•  " + b, "sz": 11.8, "c": INK_SOFT, "line": 1.25, "sa": 7}
                 for b in bullets]
        text(s, x + Inches(0.24), Inches(3.78), cw - Inches(0.48), Inches(2.3), paras)
    footer_note(s, "Цифровая ценность: данные диагностики превращаются "
                   "в персональное решение и в управленческое решение по курсу.")
    return s


def slide_smarter(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 1, ч. 1 · Целеполагание", "Цель проекта, разобранная по SMARTER", 5)
    rect(s, MARGIN, Inches(1.9), Inches(4.55), Inches(4.42), fill=INK, radius=0.04)
    text(s, MARGIN + Inches(0.3), Inches(2.06), Inches(3.95), Inches(0.3),
         [{"t": "ФОРМУЛИРОВКА ЦЕЛИ", "sz": 10.5, "b": True, "c": MINT_LIGHT}])
    text(s, MARGIN + Inches(0.3), Inches(2.42), Inches(3.95), Inches(2.9),
         [{"t": "Внедрить AI-тьютора, который строит персональную траекторию "
                "и даёт обратную связь 24/7, чтобы к концу 2027/28 учебного года "
                "поднять долю сдачи модуля с первой попытки с 55% до 70% "
                "и снизить отсев на 20%.",
           "sz": 13.5, "c": PAPER, "line": 1.35}])
    rect(s, MARGIN + Inches(0.3), Inches(5.42), Inches(3.95), Inches(0.72),
         fill=NAVY_SOFT, radius=0.06)
    text(s, MARGIN + Inches(0.46), Inches(5.42), Inches(3.65), Inches(0.72),
         [{"t": "Объект: дисциплина «Основы Python и анализа данных», "
                "1–2 курс ИТ-направлений", "sz": 10.5, "c": LIGHT_MUTED, "line": 1.2}],
         anchor=MSO_ANCHOR.MIDDLE)

    rows = [
        ["Критерий", "Что зафиксировано", "Проверяемое значение"],
        ["S · Specific", "Студенты 1–2 курса, одна дисциплина",
         "Кабинет + панель + LTI"],
        ["M · Measurable", "Пять метрик с числом и методом замера",
         "70% / −20% / −40% / NPS 45"],
        ["A · Achievable", "Открытые LLM, RAG, команда 8 человек",
         "MVP за 6 месяцев"],
        ["R · Relevant", "KPI вуза: качество, удержание, нагрузка",
         "Связь с программой развития"],
        ["T · Time bound", "Три реперные точки по годам",
         "06.2027 / 12.2027 / 12.2028"],
        ["E · Evaluation", "Ежемесячный обзор, A/B, отчёт заказчику",
         "Go/no-go на каждой вехе"],
        ["R · Readjust", "Пересмотр маршрутов и порогов при дрейфе",
         "Согласие < 85% → аудит"],
    ]
    widths = [Inches(1.35), Inches(3.05), Inches(2.5)]
    table_rows(s, MARGIN + Inches(4.78), Inches(1.9), widths, rows, Inches(0.552),
               body_sz=10.2, head_sz=10.2)
    return s


def slide_okr(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, "СРС 1, ч. 1 · OKR", "Цель и ключевые результаты с базой и методом замера", 6)
    rect(s, MARGIN, Inches(1.9), CONTENT_W, Inches(0.62), fill=SOFT_BLUE, radius=0.06)
    text(s, MARGIN + Inches(0.26), Inches(1.9), CONTENT_W - Inches(0.52), Inches(0.62),
         [{"t": "Objective:  повысить успеваемость и удержание студентов "
                "за счёт персональной поддержки на каждом шаге дисциплины",
           "sz": 13, "b": True, "c": ACCENT_DARK}], anchor=MSO_ANCHOR.MIDDLE)
    rows = [
        ["Key Result", "База", "Цель", "Как замеряем"],
        ["KR1. Доля сдачи модуля с 1-й попытки", "55%", "70%", "Выгрузка LMS по когорте"],
        ["KR2. Отсев / не сдали по дисциплине", "100%", "−20%", "Сравнение с контрольной группой"],
        ["KR3. Согласие автопроверки с экспертом", "—", "≥ 90%", "Слепая выборка 300 работ"],
        ["KR4. Время преподавателя на проверку", "100%", "−40%", "Тайм-трекинг 20 преподавателей"],
        ["KR5. NPS студентов / WAU к MAU", "—", "45 / 60%", "Опрос после модуля, аналитика"],
    ]
    widths = [Inches(4.7), Inches(1.2), Inches(1.3), Inches(4.45)]
    table_rows(s, MARGIN, Inches(2.78), widths, rows, Inches(0.47), body_sz=11)

    rect(s, MARGIN, Inches(5.78), Inches(5.62), Inches(0.88), fill=CARD, line=BORDER,
         radius=0.05)
    text(s, MARGIN + Inches(0.24), Inches(5.78), Inches(5.2), Inches(0.88),
         [{"t": "Метрика без владельца не считается: у каждого KR есть "
                "ответственный и дашборд.", "sz": 11.5, "c": INK_SOFT, "line": 1.25}],
         anchor=MSO_ANCHOR.MIDDLE)
    rect(s, MARGIN + Inches(5.84), Inches(5.78), Inches(5.62), Inches(0.88), fill=CARD,
         line=BORDER, radius=0.05)
    text(s, MARGIN + Inches(6.08), Inches(5.78), Inches(5.2), Inches(0.88),
         [{"t": "Сравнение только с контрольной группой — иначе это "
                "не эффект продукта, а сезонность.", "sz": 11.5, "c": INK_SOFT,
           "line": 1.25}], anchor=MSO_ANCHOR.MIDDLE)
    return s
