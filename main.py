from pathlib import Path

ENTRY = """Cardamom over Creamed Cedar — 20% Santal 33-inspired EDP: 10.00 g concentrate + 40.00 g perfumer's alcohol = 50.00 g.
TOP 0.45 g: cardamom 0.35, violet leaf 0.10.
HEART 1.65 g: Hedione 0.75, alpha-ionone 0.45, cypriol 0.25, orris butter 0.20.
BASE 7.90 g: Iso E Super 2.80, Sandalore 1.90, Javanol 0.85, Virginia cedarwood 0.85, ambroxide 0.55, ethylene brassylate 0.55, labdanum 0.35, rectified birch tar 0.05.
(0.45+1.65+7.90=10.00 g)
Method: weigh (0.01 g scale) into glass; warm orris/labdanum at 35°C bain-marie till pourable. Add base, heart, top; swirl, cap, rest 7 days dark. Add alcohol, shake, macerate 4 weeks cool/dark; blotter-test weeks 2/4; filter only if hazy.
Warm creamy sandalwood, cedar/Iso E Super wood, papyrus cypriol, iris-violet softness, faint smoky leather, cardamom lift; none dominates.
Safety: patch-test 1 drop inner elbow, wait 24 h; stop if red, itchy, or burning. Avoid broken skin, eyes, flame; check supplier IFRA limits.
"""


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
