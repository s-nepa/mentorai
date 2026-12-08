"""Сборка итоговой презентации MentorAI."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import slides_a
import slides_b
import slides_c
from deck_kit import new_deck


def main() -> None:
    prs = new_deck()
    slides_a.slide_title(prs)
    slides_a.slide_problem(prs)
    slides_a.slide_solution(prs)
    slides_a.slide_value(prs)
    slides_a.slide_smarter(prs)
    slides_a.slide_okr(prs)
    slides_b.slide_capabilities(prs)
    slides_b.slide_ai_shift(prs)
    slides_b.slide_canvas(prs)
    slides_b.slide_segments(prs)
    slides_b.slide_revenue(prs)
    slides_b.slide_unit(prs)
    slides_c.slide_charter(prs)
    slides_c.slide_plan(prs)
    slides_c.slide_team(prs)
    slides_c.slide_risks(prs)
    slides_c.slide_metrics(prs)
    slides_c.slide_final(prs)

    out = Path(__file__).resolve().parent.parent / "AI-тьютор_презентация.pptx"
    prs.save(out)
    print(f"Готово: {out} ({len(prs.slides.__iter__.__self__._sldIdLst)} слайдов)")


if __name__ == "__main__":
    main()
