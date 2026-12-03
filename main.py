"""Fridge Raid Breakfast: The $5 Student Recipe Contest (make.fun).

Writes one complete recipe to /output/entry.txt: a 10-minute,
high-protein breakfast a student can cook from a basic fridge.

Pure standard library, no network, no randomness: the output is a
fixed text, so every run is byte-identical.

Gate (RULES.txt): the scorer wants /output/entry.txt as UTF-8 text of
1 to 1000 characters, not only white space; the asserts below check
that before anything is written.
"""

import hashlib
import os
import sys

ENTRY = """FRIDGE-RAID FIRECRACKER EGGS ON TOAST
One pan, one hob, 10 minutes. About 40 g protein per serving.

You need (serves 1):
- 3 eggs
- 2 slices of bread
- 100 g Greek yogurt
- 30 g grated cheese
- 60 g frozen spinach
- 1 tsp butter, 1 tsp oil
- A pinch of chilli flakes, salt and pepper

1. Heat the oil in the pan on medium heat. Add the spinach and cook 2 minutes until the water is gone.
2. Whisk the eggs with the yogurt, half the cheese, salt and pepper until smooth.
3. Melt the butter, pour in the eggs and stir slowly for about 2 minutes until just set and creamy.
4. Toast the bread, butter it and sprinkle over the rest of the cheese.
5. Pile the eggs onto the toast, scatter the chilli flakes on top and eat while it is hot.

Why it works: the yogurt makes the eggs fluffy, the cheese melts right through, and the chilli wakes you up. About 40 g protein: eggs ~18 g, yogurt ~10 g, cheese ~7 g, bread ~7 g."""

# Gate: 1 to 1000 characters, not only white space.
assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, outside 1-1000"
assert ENTRY.strip(), "entry is only white space"


def main() -> int:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"{len(ENTRY.split())} words, md5={hashlib.md5(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
