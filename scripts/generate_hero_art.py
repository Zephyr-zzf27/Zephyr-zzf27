"""Generate restrained 920x220 museum-grade archival SVG plates for Zephyr-zzf27 GitHub Profile."""
import os
from scipy import special

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)


def render_plate(theme="light"):
    W, H = 920, 220
    is_light = theme == "light"

    bg1 = "#FDFCF9" if is_light else "#13161D"
    bg2 = "#F5F3EC" if is_light else "#181C25"
    border = "#E2DFD7" if is_light else "#262B35"
    grid_col = "#E7E3D9" if is_light else "#232936"

    ink = "#16181D" if is_light else "#EEF0F4"
    ink2 = "#4B5563" if is_light else "#9CA3AF"
    ink3 = "#6B7280" if is_light else "#788292"
    accent = "#123B5D" if is_light else "#7DA6D6"
    terra = "#9A3412" if is_light else "#D98A54"
    pine = "#1F6E5C" if is_light else "#5CA895"
    node_bg = "#FFFFFF" if is_light else "#171A21"

    grid_lines = []
    for x in range(440, W, 24):
        grid_lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{grid_col}" stroke-width="0.7"/>')
    for y in range(20, H, 24):
        grid_lines.append(f'<line x1="440" y1="{y}" x2="{W}" y2="{y}" stroke="{grid_col}" stroke-width="0.7"/>')

    # Exact cylindrical core Bessel J0(2.4048*r/R) level contours centered at (740, 112)
    cx, cy = 740, 112
    contours = []
    for frac, op, sw in [(0.18, 0.45, 1.15), (0.34, 0.36, 1.05), (0.50, 0.27, 0.95), (0.67, 0.20, 0.90), (0.84, 0.14, 0.85), (1.00, 0.09, 0.80)]:
        r = frac * 124
        rx, ry = r * 1.15, r * 0.78
        dash = ' stroke-dasharray="3 4"' if frac == 1.00 else ""
        contours.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{accent}" stroke-opacity="{op:.2f}" stroke-width="{sw}"{dash}/>')
    contours.append(f'<line x1="{cx-155}" y1="{cy}" x2="{cx+155}" y2="{cy}" stroke="{accent}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>')
    contours.append(f'<line x1="{cx}" y1="{cy-100}" x2="{cx}" y2="{cy+100}" stroke="{accent}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>')

    pts = []
    for k in range(-64, 65):
        u = k / 64.0
        px = cx + u * 130
        py = cy - float(special.j0(2.4048255577 * abs(u))) * 62 + 22
        pts.append(f"{px:.1f},{py:.1f}")
    bessel_curve = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{terra}" stroke-opacity="0.72" stroke-width="1.5"/>'

    # 7-Node Closed Loop Ring overlaid cleanly on right half
    nodes = [
        (566, 152, "∮", accent),
        (612, 102, "σ", accent),
        (668, 64,  "∇²", accent),
        (736, 48,  "Ω", pine),
        (804, 68,  "∂T", terra),
        (856, 114, "μ", accent),
        (812, 168, "⇌", terra),
    ]
    spine_edges = []
    for i in range(len(nodes)):
        x1, y1, _, _ = nodes[i]
        x2, y2, _, _ = nodes[(i + 1) % len(nodes)]
        dash = ' stroke-dasharray="4 3"' if i == len(nodes) - 1 else ""
        spine_edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{accent}" stroke-opacity="0.42" stroke-width="1.2"{dash}/>')

    spine_nodes = []
    for nx, ny, sym, col in nodes:
        spine_nodes.append(f'<circle cx="{nx}" cy="{ny}" r="12.5" fill="{node_bg}" stroke="{col}" stroke-width="1.25"/>')
        spine_nodes.append(f'<text x="{nx}" y="{ny+4.2}" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-size="11.5" font-weight="700" fill="{col}">{sym}</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Zefeng Zhang — Computational Nuclear Engineering Suite">
  <defs>
    <linearGradient id="plateBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="fadeGrid" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="white" stop-opacity="0"/>
      <stop offset="44%" stop-color="white" stop-opacity="0.12"/>
      <stop offset="64%" stop-color="white" stop-opacity="1"/>
      <stop offset="100%" stop-color="white" stop-opacity="0.96"/>
    </linearGradient>
    <mask id="rightMask"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#fadeGrid)"/></mask>
    <clipPath id="plateClip"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10"/></clipPath>
  </defs>

  <g clip-path="url(#plateClip)">
    <rect width="{W}" height="{H}" fill="url(#plateBg)"/>
    <g mask="url(#rightMask)">
      {''.join(grid_lines)}
      {''.join(contours)}
      {bessel_curve}
      {''.join(spine_edges)}
      {''.join(spine_nodes)}
    </g>

    <text x="40" y="60" fill="{ink}" font-family="Georgia,'Songti SC',serif" font-size="30" font-weight="700" letter-spacing="-0.4">Zefeng Zhang</text>
    <text x="266" y="60" fill="{ink3}" font-family="Georgia,'Songti SC',serif" font-size="18" font-weight="400">张泽峰</text>
    <text x="40" y="88" fill="{ink2}" font-family="Inter,'Microsoft YaHei',system-ui,sans-serif" font-size="13.2">Nuclear Engineering &amp; Computational Physics · Harbin Engineering University</text>
    <line x1="40" y1="106" x2="500" y2="106" stroke="{border}" stroke-width="1"/>
    <text x="40" y="130" fill="{accent}" font-family="JetBrains Mono,Consolas,monospace" font-size="11.2" font-weight="600">FLAGSHIP · ANL-7416 IAEA-2D/3D (+2.68 pcm) · HEU Marine IPWR Digital Twin</text>
    <text x="40" y="152" fill="{terra}" font-family="JetBrains Mono,Consolas,monospace" font-size="11" font-weight="600">SPINE    · 01 ∮ → 02 σ → 03 ∇² → 04 Ω → 05 ∂T → 06 μ → 07 ⇌ → 01 ∮</text>
    <text x="40" y="174" fill="{pine}" font-family="JetBrains Mono,Consolas,monospace" font-size="10.5">VERIFIED · 9 Repositories · 187 Unit Tests · 115 Bilingual Monographs (EN/ZH)</text>
    <text x="40" y="198" fill="{ink3}" font-family="JetBrains Mono,Consolas,monospace" font-size="10.5">zephyr-zzf27.github.io</text>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="{border}" stroke-width="1"/>
</svg>
'''
    out = os.path.join(ASSETS, f"hero-plate-{theme}.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"WROTE {out}")


if __name__ == "__main__":
    render_plate("light")
    render_plate("dark")
