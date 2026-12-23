import os

ENTRY = """Santal 33-inspired kitchen batch, makes 50g. Need scale, glass bottle, droppers, perfumer's alcohol.
TOP: cardamom oil 20 drops, violet leaf 10 drops.
HEART: iris butter 1g, violet flower oil 1g, papyrus oil 1g.
BASE: sandalwood oil 4g, cedarwood 2g, amber oil 1g, leather accord 20 drops.
Oils about 10g; sandalwood leads, leather whispers.
1. Add base, then heart, then top. Swirl 1 minute.
2. Add 40g perfumer's alcohol (1 part oils to 4 parts alcohol). Cap, shake 30 seconds.
3. Macerate dark cupboard 14 days; shake gently days 1, 3, 7. Smell days 7 and 14.
Fixes: too sharp/leathery, stir in 1g sandalwood + 4g alcohol, rest 3 days. Too dry/woody, add 10 drops violet + 1g iris. Fades before 4h, next batch 12g oils to 38g alcohol.
Wear 2 neck, 1 wrist: cardamom 15 min, iris-papyrus 1-3h, creamy sandalwood-leather 6-8h.
Safety: patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Never on broken/irritated skin or eyes; keep from flame and children. Inspired-by only."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
