"""Vibe Check.

One line, 1 to 199 characters, naming the vibe a codebase gives
off: one sentence, funny and specific. The program weighs
candidates the way the brief does: the codebase's vibe first,
then specificity (a habit, file, or naming scheme only that
codebase would have), then a laugh of recognition, then truth,
then freshness away from stock spaghetti-and-TODO lines.
"""

import os

LIMIT = 199

CANDIDATES = [
    "My codebase is a tangled mess of spaghetti code and TODO "
    "comments that nobody understands anymore.",
    "My codebase gives off the vibe of a house where every room "
    "was renovated by a different landlord who left the old "
    "wiring live behind the new wall.",
    "My codebase feels like a group chat where one file from "
    "2019 still answers every question and nobody knows why.",
    "My codebase gives off museum vibes: everything is labelled "
    "do not touch, and the labels are older than the staff.",
    "My codebase is a kitchen where the recipe book says "
    "temporary on page one and permanent everywhere after.",
    "My codebase gives off haunted-house vibes: utils_final2.py "
    "answers questions nobody asked, and nobody dares delete it "
    "because billing imports it.",
]

# Specifics only one codebase would have.
SPECIFIC = (".py", "utils", "billing", "imports", "2019", "2021",
            "final2", "labelled", "recipe", "wiring")
# Stock lines earn nothing unless bent somewhere new.
STOCK = ("spaghetti", "todo", "tangled mess", "legacy code")


def score(text):
    low = text.lower()
    points = 0
    if "codebase" in low:
        points += 6                        # names the vibe's source
    points += 5 * sum(w in low for w in SPECIFIC)
    if any(w in low for w in STOCK):
        points -= 10
    if text.count(".") == 1:
        points += 3                        # one sentence
    if len(text) > LIMIT:
        points -= 100
    points -= abs(len(text) - 145) // 18
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
