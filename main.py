"""Write the Santal 33-inspired kitchen perfumery formula entry."""

import os

ENTRY = """Santal 33-inspired EDP — 10.00 g concentrate, diluted to 50.00 g at 20%.
TOP 0.45 g: cardamom oil 0.35; violet leaf absolute 0.10.
HEART 1.65 g: Hedione 0.75; alpha-ionone 0.45; cypriol oil 0.25; orris butter 0.20.
BASE 7.90 g: Iso E Super 2.80; Sandalore 1.90; Javanol 0.85; Virginia cedarwood 0.85; ambroxide 0.55; ethylene brassylate 0.55; labdanum absolute 0.35; rectified birch tar 0.05.
Creamy sandalwood core; cedar/cypriol papyrus dryness, powdery iris-violet, soft leather smoke.
Blend: warm Javanol/labdanum/orris in a 35°C bath until pourable. Weigh base, heart, then top into amber glass (0.01 g scale); stir 2 min, rest 7 days dark. Add 40.00 g perfumer's alcohol (50.00 g total, 20%), shake until clear, macerate 4 weeks cool/dark, shaking daily week 1; blotter-test weeks 2 and 4, filter only if hazy.
Patch test: 1 drop inside elbow, wait 24 h; do not wear if redness/itching/burning occurs. Keep off broken skin/eyes, away from flame; check IFRA limits first.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
