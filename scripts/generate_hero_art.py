"""Generate restrained 880x200 museum-grade archival SVG plates for Zephyr-zzf27 GitHub Profile."""
import math
import os
from scipy import special

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)


def render_plate(theme="light"):
    W, H = 880, 200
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
    node_bg = "#FFFFFF" if is_light else "#171A21"

    # Subtle fading coordinate grid on the right half
    grid_lines = []
    for x in range(340, W, 24):
        grid_lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{grid_col}" stroke-width="0.75"/>')
    for y in range(20, H, 24):
        grid_lines.append(f'<line x1="340" y1="{y}" x2="{W}" y2="{y}" stroke="{grid_col}" stroke-width="0.75"/>')

    # Mathematical cylindrical core Bessel J0(2.4048*r/R) level contours centered at (726, 102)
    cx, cy = 726, 102
    contours = []
    for frac, op, sw in [(0.18, 0.50, 1.15), (0.34, 0.40, 1.05), (0.50, 0.30, 0.95), (0.67, 0.22, 0.90), (0.84, 0.15, 0.85), (1.00, 0.10, 0.80)]:
        r = frac * 116
        # Slight perspective ellipse for architectural depth
        rx, ry = r * 1.12, r * 0.78
        dash = ' stroke-dasharray="3 4"' if frac == 1.00 else ""
        contours.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{accent}" stroke-opacity="{op:.2f}" stroke-width="{sw}"{dash}/>'
        )
    # Crosshair axes through core center
    contours.append(f'<line x1="{cx-140}" y1="{cy}" x2="{cx+138}" y2="{cy}" stroke="{accent}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>')
    contours.append(f'<line x1="{cx}" y1="{cy-98}" x2="{cx}" y2="{cy+96}" stroke="{accent}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>')

    # Exact Bessel J0(2.4048*u) radial profile plotted subtly across the center line
    pts = []
    for k in range(-60, 61):
        u = k / 60.0
        px = cx + u * 118
        py = cy - float(special.j0(2.4048255577 * abs(u))) * 58 + 20
        pts.append(f"{px:.1f},{py:.1f}")
    bessel_curve = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{terra}" stroke-opacity="0.72" stroke-width="1.45"/>'

    # 5-Node Logical Dependency Spine overlaid cleanly on the right
    nodes = [
        (542, 148, "∮", accent),
        (602, 114, "∇²", accent),
        (672, 74, "Ω", accent),
        (748, 56, "∂T", terra),
        (824, 88, "μ", accent),
    ]
    spine_edges = []
    for i in range(len(nodes) - 1):
        x1, y1, _, _ = nodes[i]
        x2, y2, _, _ = nodes[i + 1]
        spine_edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{accent}" stroke-opacity="0.38" stroke-width="1.15"/>')

    spine_nodes = []
    for nx, ny, sym, col in nodes:
        spine_nodes.append(f'<circle cx="{nx}" cy="{ny}" r="12" fill="{node_bg}" stroke="{col}" stroke-width="1.2"/>')
        spine_nodes.append(f'<text x="{nx}" y="{ny+4.2}" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-size="11.5" font-weight="700" fill="{col}">{sym}</text>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Zefeng Zhang — Nuclear Engineering and Mathematical Physics">
  <defs>
    <linearGradient id="plateBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="fadeGrid" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="white" stop-opacity="0"/>
      <stop offset="35%" stop-color="white" stop-opacity="0.18"/>
      <stop offset="62%" stop-color="white" stop-opacity="1"/>
      <stop offset="100%" stop-color="white" stop-opacity="0.95"/>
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

    <text x="42" y="66" fill="{ink}" font-family="Georgia,'Songti SC',serif" font-size="30" font-weight="700" letter-spacing="-0.4">Zefeng Zhang</text>
    <text x="268" y="66" fill="{ink3}" font-family="Georgia,'Songti SC',serif" font-size="18" font-weight="400">张泽峰</text>
    <text x="42" y="96" fill="{ink2}" font-family="Inter,'Microsoft YaHei',system-ui,sans-serif" font-size="13.5">Nuclear Engineering &amp; Mathematical Physics · Harbin Engineering University</text>
    <line x1="42" y1="116" x2="430" y2="116" stroke="{border}" stroke-width="1"/>
    <text x="42" y="140" fill="{accent}" font-family="JetBrains Mono,Consolas,monospace" font-size="11.5" font-weight="600">01 ∮ Complex &amp; PDEs  →  02 ∇² Reactor  →  03 Ω Monte Carlo</text>
    <text x="42" y="160" fill="{terra}" font-family="JetBrains Mono,Consolas,monospace" font-size="11.5" font-weight="600">→  04 ∂T Thermal-Hydraulics  →  05 μ Shielding &amp; Optics</text>
    <text x="42" y="182" fill="{ink3}" font-family="JetBrains Mono,Consolas,monospace" font-size="10.5">zephyr-zzf27.github.io</text>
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
