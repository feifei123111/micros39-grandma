"""Explain Your Job to Grandma in One Line.

Shortlist, judged on instant clarity for grandma plus a laugh (25 words max):
  a) Prompt engineer as polite robot-librarian trainer -- funny, job stays fuzzy.
  b) Data analyst counting beans that confess -- vivid, slightly cryptic.
  c) Cloud engineer mending invisible filing cabinets of family photos,
     mostly by switching them off and on -- job, image and joke all land.
  d) Influencer renting out her kitchen table to advertisers -- clear, sour.
  e) Cybersecurity guard checking locks on a house made of passwords --
     neat metaphor, but the laugh arrives late.
  f) UX designer moving door handles so nobody walks into glass -- gentle.
Winner: (c); grandma owns photos and filing cabinets, so nothing needs
a footnote, and the off-and-on confession is the punchline.
"""

from pathlib import Path

LINE = (
    "Grandma, I'm a cloud engineer: I fix the invisible filing cabinets "
    "where everyone's photos live, mostly by turning them off and on again."
)


def guard(line: str) -> None:
    # One sentence, <=25 words, inside the 200-character gate.
    assert line.count(".") == 1 and line.endswith(".")
    assert len(line.split()) <= 25, len(line.split())
    assert 1 <= len(line) <= 200, len(line)


def emit() -> None:
    guard(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
