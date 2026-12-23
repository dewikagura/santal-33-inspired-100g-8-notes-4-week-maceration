# Kitchen-table sandalwood blend, small beginner batch.
import os

ENTRY = """Santal 33-Inspired Perfume — Beginner 100.0 g Recipe

An inspired-by home blend, not the original formula.

Ingredients — 100.0 g total:
Perfumer's alcohol 80.0 g
Sandalwood oil 5.0 g
Iris (orris) butter 3.0 g
Leather accord 2.5 g
Cedarwood oil 2.5 g
Ambrox (ambroxide) 2.0 g
Papyrus oil 2.0 g
Violet leaf absolute 1.5 g
Cardamom oil 1.5 g

Method:
1. Weigh base notes into a clean glass bottle: sandalwood, iris, leather, cedarwood, ambrox, papyrus.
2. Add heart note violet, then top note cardamom last.
3. Add alcohol, cap, shake gently 30 seconds.
4. Macerate 4 weeks in a cool, dark place; shake daily in week 1. Rest 48 hours, then bottle.

Patch-test warning: Apply a drop to inner wrist, wait 24 hours. Stop use if irritation occurs. External use only; keep from eyes, flame, and children.

Cardamom sparkles first, violet-iris softens the middle, sandalwood-leather stays warm and creamy.
"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
