#!/usr/bin/env python3
"""Write a Santal 33-inspired kitchen perfumery formula to /output/entry.txt."""

LINES = [
    "Santal Bench 33 - inspired-by EDP (10.00 g)",
    "Top: cardamom oil 0.30 g, bergamot FCF 0.20 g, violet leaf absolute (10% in DPG) 0.10 g.",
    "Heart: Hedione 1.20 g, alpha-isomethyl ionone 0.60 g, cypriol oil 0.15 g.",
    "Base: Sandalore 2.20 g, Iso E Super 2.00 g, Ebanol 0.80 g, galaxolide 0.80 g, Virginia cedarwood 0.70 g, ambroxan 0.60 g, Javanol 0.25 g, isobutyl quinoline (1% in DPG) 0.10 g.",
    "Total: 0.60 + 1.95 + 7.45 = 10.00 g. Creamy sandalwood leads; ionone adds iris-violet powder, cypriol/quinoline a dry leather shadow.",
    "On a 0.01 g scale, warm-dissolve ambroxan/galaxolide in Sandalore/Iso E Super, add base, heart, then top; stir, seal, macerate 7 days dark/cool.",
    "Dilute 15% EDP: 1.50 g concentrate + 8.50 g perfumer's alcohol; rest 14 days (shake daily week 1), chill-filter into a dark spray bottle.",
    "Safety: check supplier SDS/IFRA limits; bergamot must be FCF. Patch-test one spray inside the elbow for 24-48 h; use only with no redness/itch. Avoid broken skin, eyes and flame; stop if irritated.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
