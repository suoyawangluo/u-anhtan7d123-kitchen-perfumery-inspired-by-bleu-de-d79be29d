import os

ENTRY = """Bleu, Inspired-By Kitchen Perfume (30 g, 15%)
An original blend from the public notes only, not the proprietary formula.
- 0.9 g lemon, 0.8 g grapefruit, 0.2 g mint (top)
- 0.4 g ginger (heart)
- 1.0 g cedarwood, 0.8 g sandalwood, 0.4 g incense (base)
- 25.5 g perfumer's alcohol
Bright citrus, cool mint and warm ginger over dry cedar, soft sandalwood and a wisp of incense.
1. Weigh base oils into a clean glass bottle, add ginger, then top oils; swirl 1 minute.
2. Add the alcohol, cap and shake 30 seconds.
3. Macerate in a dark, cool cupboard for 2 weeks, shaking daily for the first week.
4. If cloudy, pass through a coffee filter into a spray bottle.
Safety: patch-test one dab on the inner elbow, wait 24 hours; stop if red or itchy, and keep citrus on skin out of strong sun.
"""

assert len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
