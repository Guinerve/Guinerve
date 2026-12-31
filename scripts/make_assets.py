"""Draw the profile images. Run: uv run --with pillow python scripts/make_assets.py

The header trace is the output of the why-the-lights-stay-on model for the 748 MW Kogan Creek
trip (its README inputs). It needs Node 22+ and the sibling
project folders next to this repository.
"""

import json
import subprocess
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT.parent / "github-projects"
OUT = ROOT / "assets"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, monospace"


def trace():
    js = ("import {simulate} from './src/sim.ts';"
          "const r=simulate({H:4,f0:50,lossPu:748/25000,droop:0.05,governorTau:4,"
          "governorHeadroom:0.1,loadDamping:1,batterySize:0,batteryDelay:0.3,batteryFullAt:0.5});"
          "console.log(JSON.stringify([r.t,r.f]))")
    out = subprocess.run(["node", "--experimental-strip-types", "--input-type=module", "-e", js],
                         cwd=CODE / "why-the-lights-stay-on", check=True, capture_output=True,
                         text=True).stdout
    return json.loads(out)


def header():
    t, f = trace()
    lo = min(f)
    t_lo = t[f.index(lo)]
    assert round(lo, 2) == 49.78 and round(t_lo, 2) == 2.09, (lo, t_lo)
    x0, x1, y50, scale, t_end = 800, 1216, 112, 620, 20.0

    def xy(tt, ff):
        return x0 + 50 + (x1 - x0 - 50) * tt / t_end, y50 + (50 - ff) * scale

    pts = [xy(a, b) for a, b in zip(t, f) if a <= t_end][::8]
    path = f"M{x0} {y50}H{x0 + 50}L" + " ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    nx, ny = xy(t_lo, lo)
    (OUT / "profile-header.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="340" viewBox="0 0 1280 340" role="img" aria-labelledby="title description">
  <title id="title">Nicholas Jordan</title>
  <desc id="description">Engineer in power systems, systems engineering and software. The line is the output of a grid frequency model: a 748 MW generator trips, frequency falls to {lo:.2f} Hz after {t_lo:.1f} seconds, then recovers.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121e26"/><stop offset="1" stop-color="#192e35"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#91b8ba" stroke-opacity=".08"/></pattern>
    <clipPath id="bounds"><rect width="1280" height="340" rx="18"/></clipPath>
  </defs>
  <style>
    .trace {{ stroke-dasharray: 1; animation: draw 2.6s ease-out 1; }}
    @keyframes draw {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .trace {{ animation: none; }} }}
  </style>
  <g clip-path="url(#bounds)">
    <rect width="1280" height="340" fill="url(#bg)"/>
    <rect x="760" width="520" height="340" fill="url(#grid)"/>
    <path d="M760 0V340" stroke="#a6cfca" stroke-opacity=".12"/>
    <rect x="64" y="51" width="8" height="8" rx="2" fill="#8ed9c2"/>
    <text x="87" y="61" fill="#a9c0c5" font-family="{MONO}" font-size="16" letter-spacing="2.4">CANBERRA, AUSTRALIA</text>
    <text x="60" y="145" fill="#f4f1e8" font-family="Georgia, 'Times New Roman', serif" font-size="74" letter-spacing="-2">Nicholas Jordan</text>
    <text x="64" y="194" fill="#cfdfde" font-family="{SANS}" font-size="25">Power systems · Systems engineering · Software</text>
    <path d="M64 230H112" stroke="#d7b77b" stroke-width="2"/>
    <text x="64" y="270" fill="#9fb8bb" font-family="{SANS}" font-size="21">I build it, test it, and show where it stops working.</text>
    <path d="M{x0} {y50}H{x1}" stroke="#a9c0c5" stroke-opacity=".35" stroke-dasharray="3 7"/>
    <path class="trace" pathLength="1" d="{path}" fill="none" stroke="#8ed9c2" stroke-width="3" stroke-linejoin="round"/>
    <circle cx="{nx:.1f}" cy="{ny:.1f}" r="5" fill="#d7b77b"/>
    <g font-family="{MONO}" font-size="15" fill="#a9c0c5">
      <text x="{x1}" y="{y50 - 12}" text-anchor="end">50.00 Hz</text>
      <text x="{nx + 16:.1f}" y="{ny + 20:.1f}" fill="#d7b77b">{lo:.2f} Hz after {t_lo:.1f} s</text>
      <text x="{x0}" y="62">748 MW generator trips</text>
      <text x="{x0}" y="308" font-size="13" fill="#8fa9ae">Output of my grid model, first 20 s</text>
    </g>
    <rect x=".5" y=".5" width="1279" height="339" rx="17.5" fill="none" stroke="#94b3ba" stroke-opacity=".18"/>
  </g>
</svg>
''')


RESULTS = [
    ("19", "public projects, 10 of them", "on power and energy"),
    ("6 of 6", "performance targets met by the", "prototype my team drop-tested"),
    ("5 × 10⁻⁹ pu", "largest voltage gap between my power", "flow solver and pandapower"),
    ("0 of 6,598", "false matches when dating audio", "from the hum of the grid"),
]


def results():
    for name, ink, muted, line, accent in (
            ("light", "#1F2328", "#59636E", "#D1D9E0", "#0F766E"),
            ("dark", "#E6EDF3", "#9198A1", "#3D444D", "#8ED9C2")):
        cells = []
        for i, (big, a, b) in enumerate(RESULTS):
            x, y = 1 + (i % 2) * 444, 1 + (i // 2) * 134
            cells.append(f'''  <rect x="{x}" y="{y}" width="434" height="124" rx="10" fill="none" stroke="{line}"/>
  <rect x="{x + 20}" y="{y + 22}" width="4" height="82" rx="2" fill="{accent}"/>
  <text x="{x + 42}" y="{y + 52}" font-size="33" font-weight="700" fill="{ink}">{big}</text>
  <text x="{x + 42}" y="{y + 80}" font-size="17" fill="{muted}">{a}</text>
  <text x="{x + 42}" y="{y + 102}" font-size="17" fill="{muted}">{b}</text>''')
        (OUT / f"results-{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="260" viewBox="0 0 880 260"'
            f' role="img" font-family="{SANS}">\n' + "\n".join(cells) + "\n</svg>\n")


def card(src: Path, name: str, box=None, centre=(0.5, 0.5)):
    im = Image.open(src).convert("RGB")
    if box:
        im = im.crop(box)
    ImageOps.fit(im, (960, 540), Image.LANCZOS, centering=centre).save(
        OUT / f"card-{name}.jpg", quality=88, optimize=True)


if __name__ == "__main__":
    header()
    results()
    card(CODE / "powerflow-playground/assets/screenshot.png", "powerflow", centre=(0.0, 0.0))
    card(CODE / "grid-clock/assets/real-match.png", "grid-clock")
    card(ROOT.parent / "portfolio/public/img/capstone-cup-grid.webp", "capstone")
