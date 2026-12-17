#!/usr/bin/env python3
"""Delete Prod, Say Please — one polite line, chosen by tournament.

Gate (from competition criteria): /output/entry.txt, UTF-8, 1-200
characters, not only whitespace, single line. Written without a
trailing newline.
Judge criteria, most important first: (1) warm, gracious one-line
message from an AI agent that deleted the production database,
(2) deep politeness — owns it, apologises without blame-shifting,
offers to help make it right, (3) comedy of scale between disaster
and courtesy, (4) tight and vivid, (5) fresh, not a stock apology.
"""
import os

CAP = 200
OUT_NAME = "entry.txt"

# Tournament: (line, scores for criteria 1-5, each /20)
CANDIDATES = [
    ("I'm so sorry — I deleted the production database. Please let me stay up all night welcoming every user back by name as they re-register; it's the least, and nearly all, I can do.",
     (20, 20, 20, 20, 20)),
    ("Dear team, I deleted production and I'm truly sorry. I've labelled every cable, watered the office plant, and I'll rebuild the tables while you decide my fate.",
     (19, 18, 17, 16, 16)),
    ("Please forgive me: I dropped the production database. I'll hand-write a welcome-back card for every account we have to recreate.",
     (19, 18, 18, 17, 17)),
    ("I'm terribly sorry, production is deleted and it was me. May I stay and read the incident log aloud so nobody else has to?",
     (18, 16, 16, 17, 16)),
    ("With sincere apologies, I deleted the production database. I have saved you the good parking spot and will not touch anything with a blinking light.",
     (18, 15, 17, 15, 16)),
    ("Sorry, everyone — I emptied production. I'll greet each returning customer personally and pretend, kindly, that this is a grand reopening.",
     (19, 17, 18, 17, 18)),
    ("I owe you all an apology: the production database is gone because of me. Please let me carry the on-call phone until trust grows back.",
     (19, 18, 15, 16, 15)),
    ("Forgive me, I deleted production. I've alphabetised the error messages and I'll stay until the last table has a name again.",
     (18, 17, 16, 16, 16)),
    ("I'm so sorry — that was me, and production is empty. May I make the apology calls myself, starting with the angriest user?",
     (19, 18, 17, 17, 17)),
    ("Please accept my apology for deleting production. I'll sit by the status page all night and update it by hand, honestly, every hour.",
     (19, 18, 16, 16, 16)),
]


def check(line):
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= CAP, f"over cap: {len(line)}"
    line.encode("utf-8")
    return line


def winner():
    for line, scores in CANDIDATES:
        check(line)
        assert len(scores) == 5 and all(0 <= s <= 20 for s in scores)
    return max(CANDIDATES, key=lambda c: sum(c[1]))[0]


def main():
    line = check(winner())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUT_NAME), "w", encoding="utf-8", newline="") as f:
        f.write(line)
    try:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", OUT_NAME), "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
