"""Signature card: the name is written stroke by stroke, centered horizontally
and vertically. Follows the viewer's light/dark scheme.

Writes <OUT>/card.svg.
"""
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
OUT = os.environ.get("OUT", "dist")

W, H = 840, 300
SIG_SCALE = 1.5
WRITE_S = 2.6                     # seconds to write the whole name


def signature():
    sig = json.load(open(os.path.join(ROOT, "assets", "signature.json"), encoding="utf-8"))
    x0, y0, x1, y1 = sig["bbox"]
    span = x1 - x0
    parts = []
    for g in sig["glyphs"]:
        gx0, _, gx1, _ = g["bounds"]
        start = (gx0 - x0) / span * WRITE_S * 0.82
        dur = max(0.35, (gx1 - gx0) / span * WRITE_S * 1.6)
        parts.append(
            f'<path class="ink" pathLength="1" d="{g["d"]}" '
            f'style="animation-delay:{start:.2f}s,{WRITE_S * .8 + start * .3:.2f}s;'
            f'animation-duration:{dur:.2f}s,.9s"/>'
        )
    tx = W / 2 - (x0 + x1) / 2 * SIG_SCALE
    ty = H / 2 - (y0 + y1) / 2 * SIG_SCALE
    return f'<g transform="translate({tx:.2f},{ty:.2f}) scale({SIG_SCALE})">{"".join(parts)}</g>'


def card():
    sig = signature()

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="5hux1n">
<style>
  :root {{ --bg:#fbfaf7; --edge:#e7e3da; --ink:#1c1b19; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --bg:#111214; --edge:#26282c; --ink:#f2efe8; }}
  }}
  .bg  {{ fill: var(--bg); stroke: var(--edge); }}
  .ink {{ fill: var(--ink); fill-opacity: 0; stroke: var(--ink); stroke-width: .9; stroke-linecap: butt; stroke-linejoin: round;
          stroke-dasharray: 1; stroke-dashoffset: 1;
          animation-name: write, fill; animation-timing-function: cubic-bezier(.45,.05,.35,1), ease-out; animation-fill-mode: forwards; }}
  @keyframes write {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes fill  {{ to {{ fill-opacity: 1; stroke-width: .2; }} }}
{".ink{animation:none!important;stroke-dashoffset:0!important;fill-opacity:1!important;stroke-width:.2!important}" if os.environ.get("NOANIM") else ""}
</style>
<rect class="bg" x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18"/>

{sig}
</svg>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "card.svg"), "w", encoding="utf-8") as f:
        f.write(card())
    print("wrote", os.path.join(OUT, "card.svg"))


if __name__ == "__main__":
    main()
