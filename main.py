#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - one deterministic line."""

# Draft candidates (specific contents, cold voice, 2 AM door-swing):
# 1. "2 AM again: you stare at the kimchi you swore you'd finish in November,
#     then close me on the sour milk like I made it."
#    - Good blame-shift ending; kimchi/sour milk are specific. Slightly flat middle.
# 2. "Oh, sure, open me at 2 AM to judge the limp celery, three mustards,
#     and that takeout box older than your last relationship."
#    - Strong inventory comedy; relationship punchline is a familiar joke shape.
# 3. "You keep me at 37 degrees to preserve one egg, expired ranch, and
#     leftovers you're saving for a braver, dumber you."
#    - "braver, dumber you" lands; temperature detail sells the fridge voice.
# 4. "At 2 AM you swing me open, sigh at the pickles, and act shocked the
#     birthday cake from Tuesday hasn't become dinner."
#    - Clear scene, weaker final beat than the others.
# 5. "I hum all night guarding your half lemon, baking soda, and mystery
#     Tupperware - and you still order noodles at 2 AM."
#    - Nice hum/guard image; noodles ending is relatable but predictable.
# 6. "Close the door. The butter's sweating, the spinach has surrendered, and
#     that yogurt expired before your New Year's resolution."
#    - Vivid personification; resolution joke is well-worn.
# 7. "Sure, blame me: you bought four hot sauces, no food, and a cucumber now
#     legally a soup. I'm a fridge, not a miracle."
#    - "cucumber now legally a soup" is funny; last clause is generic.
# 8. "2 AM inventory: one beer, wilted herbs, condiments from three apartments
#     ago, and you, lit up like I'm your therapist."
#    - Great list and glow image; therapist line drifts from taking stock.
# 9. "You open me at 2 AM like answers live between the ketchup and the
#     science experiment you once called chicken soup."
#    - Specific and visual; more observational than a complaint.
# 10. "I keep your leftovers cold for days so you can sniff them at 2 AM, gag,
#     and put them back for tomorrow's sequel."
#     - Best narrative arc: the fridge's labor, the ritual, the sequel punch.
#
# Judging: #10 wins on story + complaint + ending, but "leftovers" is generic.
# Refine it with #9's chicken soup, a precise age, and the door-swing action
# from the prompt, keeping the cold, put-upon voice and the sequel punchline.

import os
from pathlib import Path

LINE = (
    "Swing me open at 2 AM, sniff the nine-day chicken soup, gag, "
    "put it back \u2014 fine, I'll keep it cold for tomorrow's sequel."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
