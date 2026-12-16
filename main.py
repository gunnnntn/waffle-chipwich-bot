#!/usr/bin/env python3
"""2AM Waffle Chipwich - three-ingredient midnight snack entry."""
import os

ENTRY = """2AM Waffle Chipwich
Ingredients (exactly 3): 2 frozen waffles, vanilla ice cream, salted potato chips.
Toast the waffles until crisp. Put a thick scoop of ice cream on one, crush a small handful of chips over it, cap with the second waffle, and press gently. Eat over the sink immediately: hot, cold, sweet, salty, crunchy in every bite. One spoon to wash, if that."""


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        out = fallback
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
