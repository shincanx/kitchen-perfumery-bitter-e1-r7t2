"""Midnight, Held Bitter - a kitchen-scale perfume formula in grams.

This entry was designed around a single tension: bitterness held
in front of sweetness, rather than sweetness softened by coffee.
That ordering matters in the weighing as much as in the wearing.
Coffee absolute is given the largest aromatic share, three grams
in a thirty gram batch, while vanilla sits just behind it at a
level that can warm the drydown without turning the opening
into a dessert accord or a gourmand blur.

The supporting structure is deliberately narrow. Jasmine and
orange blossom provide the white-floral heart, but neither is
allowed to become soapy or dominant; their combined weight is
kept below the coffee so the flowers read as a glow through
darkness instead of a bouquet placed on top of it. Pear accord
and pink pepper form a brief, bright lift at the start. They
are small on purpose, because a larger fruity top would fight
the bitter premise and make the first minute feel cheerful in
a way the rest of the formula cannot honestly sustain.

Patchouli and cedarwood anchor the base. Patchouli brings an
earthy, slightly damp depth that keeps coffee from smelling
like a flavoured drink, and cedar adds dry structure so the
vanilla has something firm to rest against. Together they also
help the composition last beyond the volatile opening.

The method follows the same logic as the proportions. Heavy,
resinous materials go into half the alcohol first, where they
have room and time to dissolve. Vanilla follows, then the
florals, and only at the end the pear and pink pepper, so the
most fragile bright notes spend the least time being worked.
Fourteen days of maceration in the dark, with daily shaking
during the first week and a quiet rest afterwards, lets the
separate absolutes stop smelling like ingredients and start
smelling like one perfume. Filtering is conditional, only if
cloudiness appears, because unnecessary filtering can strip
character along with sediment.

Safety is part of the formula, not an afterthought: a patch
test inside the elbow, a full day of waiting, and clear limits
around broken skin, eyes, pregnancy, and flammability until
the alcohol has dried on skin.

A note on balance after revision: if a first batch smells
too sharp, the correction is patience before proportion.
Coffee absolute often reads harsher in week one than it will
after the full maceration, once vanilla and cedar have had
time to round its edges. Changing the weights too early
risks chasing an unfinished perfume. Only after the rest
period should a maker judge whether bitterness is truly
ahead, or merely loud because the blend is still young.

The script itself is intentionally plain. It uses only the
standard library, writes the exact entry text plus a newline
to entry.txt inside MAKEFUN_OUTPUT_DIR, and does nothing else.
"""

import os
from pathlib import Path

ENTRY = "Midnight, Held Bitter (30g). Weigh: coffee absolute 3.0g, vanilla absolute 2.4g, jasmine absolute 1.2g, orange blossom absolute 0.9g, pear accord 0.6g, pink pepper oil 0.3g, patchouli oil 1.5g, cedarwood oil 1.8g, perfumer's alcohol 18.3g. Dissolve patchouli, cedar and coffee in half the alcohol; stir in vanilla, then jasmine and orange blossom; add pear and pink pepper last so the bright top survives; top up with the rest, cap, shake 30 seconds. Macerate 14 days dark and cool, shaking daily the first week, rest 3 days, filter if cloudy. Coffee stays ahead of vanilla, so it reads dark and bitter first, sweet only in the drydown. Patch-test inside the elbow, wait 24 hours; avoid broken skin, eyes, pregnancy; flammable until dry."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
