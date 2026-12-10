import os

# One drop is about 0.05 ml, so the 90-drop concentrate is 4.5 ml;
# diluted with 25.5 ml perfumer's alcohol it makes 30 ml at 15%.

ENTRY = """Baccarat Rouge 540 at home — 30 ml eau de parfum, 15%. Concentrate (4.5 ml, 90 drops), base first: fir balsam 12 drops, cedarwood 12, ambroxan 6 (10% dilution), oakmoss absolute 4, sugar-cane absolute 6. Heart: amberwood 14, ambergris tincture 12 — use ambrette-seed tincture, since real ambergris is whale-derived and restricted. Top last: saffron absolute 6, jasmine absolute 18. Swirl after each group. Buy the absolutes and ambroxan from a perfumery supplier; saffron from a spice shop. Macerate 4 weeks in a cool, dark cupboard, swirling weekly. Add 25.5 ml perfumer's alcohol, rest 48 hours, chill 24 hours, then filter into a 30 ml spray bottle. Wear: 2 sprays on pulse points. It is settled when the alcohol sharpness is gone and the scent turns warm, sweet and woody. Patch-test first, keep away from flames, store upright in the dark, use within 12 months."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
