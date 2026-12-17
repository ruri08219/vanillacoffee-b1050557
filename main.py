"""Cafe Noir Bloom - vanilla-coffee room scent recipe for make.fun.

Writes one short English recipe to /output/entry.txt. The recipe
rides on staged release: a vanilla-cocoa praline base blooms first
in 80C water, split coffee (toasted cracked beans slow, grounds
fast) carries the heart, and orange peel goes in last so its bright
oils stay on top - a luxury arc from ordinary kitchen ingredients,
room scent only.
"""

import os

TEXT = """Café Noir Bloom — staged vanilla-coffee room diffuser
250 ml bowl scents a room 3–4 hours.
Need: beans 18 g whole + 6 g ground, vanilla pod 2.5 g, cocoa 2 g, dark brown sugar 3 g, orange peel 1 g, cinnamon bark 0.5 g, water 250 ml at 80°C.
1. Crack beans; toast dry 90 s until glossy and nutty, not smoking.
2. Split pod; seeds, cocoa, sugar in a bowl; add water, stir 20 s. Praline base blooms first.
3. Add beans, grounds, cinnamon, pod shell; cover 5 min. Orange last, so its oils stay bright.
4. Set mid-room; re-warm gently, never boil, twice.
Scent: orange-bright espresso opening; vanilla-cocoa praline heart; warm toasted-bean, cinnamon-wood dry-down. Balanced, never bitter or sugary.
Room only — never on skin. No alcohol or oils. Keep from flame and children; discard next day."""


# Why the staging reads luxury, not kitchen: 80C water is hot enough to
# bloom vanilla seeds and cocoa but below a boil, so nothing scorches
# bitter; cracked beans release slowly while grounds release at once,
# giving the scent a heart that lasts; orange peel goes in last because
# its oils are the most volatile and would flatten if steeped early.


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-800 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-800")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def main():
    entry = normalize(TEXT)
    check_gate(entry.rstrip("\n"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
