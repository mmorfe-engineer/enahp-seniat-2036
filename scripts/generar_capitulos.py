"""Genera los 10 capítulos de investigación (site/capitulos/01.html..10.html)
integrando narración editorial, citas literales, turnos de cobertura,
gráficas económicas SVG directamente desde series.json y los 19 diagramas vectoriales.
"""
import csv
import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
OUT_DIR = SITE / "capitulos"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ORIGINAL_YT = "https://www.youtube.com/watch?v=LJ_hK7-59F0"

CAPITULOS = json.loads((ROOT / "editorial/capitulos.json").read_text(encoding="utf-8"))
INDICE = json.loads((SITE / "datos/indice.json").read_text(encoding="utf-8"))
FIGURAS = {f["id"]: f for f in json.loads((ROOT / "design/figuras.json").read_text(encoding="utf-8"))}
SERIES = json.loads((SITE / "datos/series.json").read_text(encoding="utf-8"))

with (SITE / "datos/cobertura.csv").open(encoding="utf-8", newline="") as fh:
    COBERTURA = list(csv.DictReader(fh))

SANS = "'Source Sans 3', Inter, system-ui, sans-serif"
SERIF = "'Source Serif 4', Georgia, serif"
NAVY = "#27336B"
TEAL = "#167883"
RED = "#B72038"
YELLOW = "#ECC64A"
INK = "#17243A"
MUTED = "#465369"
LINE = "#C6CCD4"


def fmt_num(val):
    if abs(val - round(val)) < 1e-9:
        s = f"{int(round(val)):,}".replace(",", ".")
        return s
    s = f"{val:,.1f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return s


def ts_to_sec(ts):
    m, s = ts.split(":")
    return int(m) * 60 + int(s)


def nice_range(values):
    lo = min(0.0, min(values))
    hi = max(0.0, max(values))
    rough = (hi - lo or 1.0) / 4.0
    base = 10 ** math.floor(math.log10(rough))
    step = next(f for f in (1, 2, 2.5, 5, 10) if f * base >= rough) * base
    mn = math.floor(lo / step) * step
    mx = max(mn + step, math.ceil(hi / step) * step)
    return mn, mx, step


def nature_es(year):
    if year < 2025:
        return "Histórico"
    if year == 2025:
        return "Estimación oficial"
    return "Proyección oficial"


def render_single_series_svg(key):
    d = SERIES[key]
    pts = d["points"]
    w, h = 820, 310
    left, right, top, bottom = 58, 756, 26, 268
    vals = [v for _, v in pts]
    mn, mx, step = nice_range(vals)
    n = len(pts)

    def x_pos(i):
        return left + i * (right - left) / max(1, n - 1)

    def y_pos(v):
        return bottom - (v - mn) * (bottom - top) / (mx - mn)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(d["name"])} ({escape(d["unit"])})">',
        f'<title>{escape(d["name"])} · {pts[0][0]}–{pts[-1][0]}</title>',
    ]

    # Projection shading (2025 -> 2036)
    idx_2025 = next((i for i, (yr, _) in enumerate(pts) if yr == 2025), None)
    if idx_2025 is not None:
        px = x_pos(idx_2025)
        parts.append(f'<rect x="{px:.1f}" y="{top}" width="{right - px:.1f}" height="{bottom - top}" fill="#f1f5f7"/>')
        parts.append(
            f'<text x="{(px + right)/2:.1f}" y="{top + 14}" font-family="{SANS}" font-size="11" '
            f'font-weight="700" letter-spacing="0.8" fill="{TEAL}" text-anchor="middle">TRAMO PROYECTADO (2026–2036)</text>'
        )

    # Horizontal grid + Y labels
    v = mn
    while v <= mx + step * 0.01:
        yy = y_pos(v)
        is_zero = abs(v) < 1e-9
        stroke = "#667587" if is_zero else "#dce1e7"
        sw = "1.5" if is_zero else "1"
        parts.append(f'<line x1="{left}" x2="{right}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{stroke}" stroke-width="{sw}"/>')
        parts.append(
            f'<text x="{left - 8}" y="{yy + 4:.1f}" font-family="{SANS}" font-size="12" fill="{MUTED}" text-anchor="end">{fmt_num(v)}</text>'
        )
        v += step

    # Line segments
    for i in range(1, n):
        yr0, v0 = pts[i - 1]
        yr1, v1 = pts[i]
        is_proj = yr1 > 2025
        is_est = yr1 == 2025
        col = TEAL if is_proj else NAVY
        dash = ' stroke-dasharray="6 4"' if is_proj else (' stroke-dasharray="3 3"' if is_est else '')
        parts.append(
            f'<line x1="{x_pos(i-1):.1f}" y1="{y_pos(v0):.1f}" x2="{x_pos(i):.1f}" y2="{y_pos(v1):.1f}" '
            f'stroke="{col}" stroke-width="2.8"{dash}/>'
        )

    # Points + X axis labels
    last_x = -999
    for i, (yr, val) in enumerate(pts):
        cx, cy = x_pos(i), y_pos(val)
        tip = f'{d["name"]} · {yr} ({nature_es(yr)}): {fmt_num(val)} {d["unit"]}'
        if yr == 2025:
            parts.append(
                f'<rect x="{cx-4.5:.1f}" y="{cy-4.5:.1f}" width="9" height="9" transform="rotate(45 {cx:.1f} {cy:.1f})" '
                f'fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"><title>{escape(tip)}</title></rect>'
            )
        elif yr < 2025:
            parts.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.8" fill="{NAVY}"><title>{escape(tip)}</title></circle>'
            )
        else:
            parts.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.8" fill="#FFFFFF" stroke="{TEAL}" stroke-width="2"><title>{escape(tip)}</title></circle>'
            )

        if i == 0 or i == n - 1 or (yr in (2021, 2023, 2025, 2027, 2029, 2031, 2033, 2035) and cx - last_x >= 48):
            lbl = f"{yr} E" if yr == 2025 else (f"{yr} P" if i == n - 1 else str(yr))
            anc = "start" if i == 0 else ("end" if i == n - 1 else "middle")
            parts.append(
                f'<text x="{cx:.1f}" y="{bottom + 22}" font-family="{SANS}" font-size="11.5" '
                f'font-weight="{"700" if yr == 2025 else "400"}" fill="{INK if yr == 2025 else MUTED}" text-anchor="{anc}">{lbl}</text>'
            )
            last_x = cx

    # Direct endpoint callouts (start, 2025, end)
    first_yr, first_val = pts[0]
    last_yr, last_val = pts[-1]
    parts.append(
        f'<text x="{x_pos(n-1) + 8:.1f}" y="{y_pos(last_val) + 4:.1f}" font-family="{SANS}" font-size="13" font-weight="700" fill="{TEAL}">{fmt_num(last_val)}</text>'
    )
    if idx_2025 is not None:
        v25 = pts[idx_2025][1]
        dy = -11 if y_pos(v25) > top + 28 else 18
        parts.append(
            f'<text x="{x_pos(idx_2025):.1f}" y="{y_pos(v25) + dy:.1f}" font-family="{SANS}" font-size="12" font-weight="700" fill="{INK}" text-anchor="middle">{fmt_num(v25)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def render_multi_series_svg(keys):
    w, h = 820, 325
    left, right, top, bottom = 58, 700, 26, 282
    palette = [NAVY, TEAL, RED, "#7A5C18"]
    dashes = ["none", "8 4", "3 3", "10 3 2 3"]
    all_pts = [SERIES[k]["points"] for k in keys]
    all_vals = [v for pts in all_pts for _, v in pts]
    mn, mx, step = nice_range(all_vals)
    years = [yr for yr, _ in all_pts[0]]
    n = len(years)

    def x_pos(i):
        return left + i * (right - left) / max(1, n - 1)

    def y_pos(v):
        return bottom - (v - mn) * (bottom - top) / (mx - mn)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Comparación de {", ".join(SERIES[k]["name"] for k in keys)}">',
        f'<title>Comparación anual ({years[0]}–{years[-1]})</title>',
    ]
    idx_2025 = next((i for i, yr in enumerate(years) if yr == 2025), None)
    if idx_2025 is not None:
        px = x_pos(idx_2025)
        parts.append(f'<rect x="{px:.1f}" y="{top}" width="{right - px:.1f}" height="{bottom - top}" fill="#f1f5f7"/>')
        parts.append(f'<line x1="{px:.1f}" x2="{px:.1f}" y1="{top}" y2="{bottom}" stroke="{LINE}" stroke-dasharray="4 3"/>')
        parts.append(
            f'<text x="{(px + right)/2:.1f}" y="{top + 14}" font-family="{SANS}" font-size="11" '
            f'font-weight="700" letter-spacing="0.8" fill="{MUTED}" text-anchor="middle">PROYECCIONES 2026–2036</text>'
        )

    v = mn
    while v <= mx + step * 0.01:
        yy = y_pos(v)
        parts.append(f'<line x1="{left}" x2="{right}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{"#667587" if abs(v)<1e-9 else "#dce1e7"}"/>')
        parts.append(
            f'<text x="{left - 8}" y="{yy + 4:.1f}" font-family="{SANS}" font-size="12" fill="{MUTED}" text-anchor="end">{fmt_num(v)}</text>'
        )
        v += step

    # X axis
    last_x = -999
    for i, yr in enumerate(years):
        cx = x_pos(i)
        if i == 0 or i == n - 1 or (yr in (2021, 2023, 2025, 2027, 2029, 2031, 2033, 2035) and cx - last_x >= 44):
            lbl = f"{yr} E" if yr == 2025 else str(yr)
            parts.append(
                f'<text x="{cx:.1f}" y="{bottom + 22}" font-family="{SANS}" font-size="11.5" '
                f'font-weight="{"700" if yr == 2025 else "400"}" fill="{INK if yr == 2025 else MUTED}" text-anchor="middle">{lbl}</text>'
            )
            last_x = cx

    # Series paths & non-overlapping right labels
    end_labels = []
    for s_idx, k in enumerate(keys):
        d = SERIES[k]
        pts = d["points"]
        col = palette[s_idx % len(palette)]
        poly = " ".join(f"{x_pos(i):.1f},{y_pos(val):.1f}" for i, (_, val) in enumerate(pts))
        dash_attr = "" if dashes[s_idx] == "none" else f' stroke-dasharray="{dashes[s_idx]}"'
        parts.append(f'<polyline points="{poly}" fill="none" stroke="{col}" stroke-width="2.6"{dash_attr}/>')
        for i, (yr, val) in enumerate(pts):
            cx, cy = x_pos(i), y_pos(val)
            tip = f'{d["name"]} · {yr} ({nature_es(yr)}): {fmt_num(val)} {d["unit"]}'
            if yr == 2025:
                parts.append(f'<rect x="{cx-3.8:.1f}" y="{cy-3.8:.1f}" width="7.6" height="7.6" transform="rotate(45 {cx:.1f} {cy:.1f})" fill="{YELLOW}" stroke="{col}" stroke-width="1.5"><title>{escape(tip)}</title></rect>')
            else:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.2" fill="{"#FFFFFF" if yr > 2025 else col}" stroke="{col}" stroke-width="1.8"><title>{escape(tip)}</title></circle>')
        short_name = d["original"].replace("Impuesto sobre la renta", "ISLR").replace("Aranceles de importación", "Aranceles").replace("Exportaciones de bienes", "Export.").replace("Importaciones de bienes", "Import.")
        if k == "non_oil_exports":
            short_name = "Exp. no hidroc."
        elif k == "non_oil_imports":
            short_name = "Imp. no hidroc."
        end_labels.append([y_pos(pts[-1][1]), short_name, fmt_num(pts[-1][1]), col])

    end_labels.sort(key=lambda item: item[0])
    for idx in range(1, len(end_labels)):
        if end_labels[idx][0] - end_labels[idx - 1][0] < 18:
            end_labels[idx][0] = end_labels[idx - 1][0] + 18
    for ly, sname, sval, col in end_labels:
        parts.append(
            f'<text x="{right + 10}" y="{ly + 4:.1f}" font-family="{SANS}" font-size="12" font-weight="700" fill="{col}">{escape(sname)}: {sval}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def render_inflation_dual_svg():
    d = SERIES["inflation"]
    pts = d["points"]
    hist = [(yr, v) for yr, v in pts if yr <= 2024]
    proj = [(yr, v) for yr, v in pts if yr >= 2025]
    w, h = 820, 315

    parts = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Inflación IPC fin de período en dos paneles: 2019–2024 y 2025–2036">',
        '<title>Inflación IPC anual de cierre en doble escala (2019–2024 y 2025–2036)</title>',
    ]

    def draw_panel(sub_pts, x0, x1, title, accent, is_proj_panel):
        top, bottom = 46, 268
        vals = [v for _, v in sub_pts]
        mn, mx, step = nice_range(vals)
        n = len(sub_pts)
        xp = lambda i: x0 + i * (x1 - x0) / max(1, n - 1)
        yp = lambda v: bottom - (v - mn) * (bottom - top) / (mx - mn)

        parts.append(f'<text x="{x0}" y="22" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="0.6" fill="{accent}">{escape(title.upper())}</text>')
        if is_proj_panel:
            parts.append(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bottom - top}" fill="#f1f5f7"/>')
        v = mn
        while v <= mx + step * 0.01:
            yy = yp(v)
            parts.append(f'<line x1="{x0}" x2="{x1}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{"#667587" if abs(v)<1e-9 else "#dce1e7"}"/>')
            parts.append(f'<text x="{x0 - 7}" y="{yy + 4:.1f}" font-family="{SANS}" font-size="11.5" fill="{MUTED}" text-anchor="end">{fmt_num(v)}%</text>')
            v += step
        for i in range(1, n):
            yr1, v1 = sub_pts[i]
            dash = ' stroke-dasharray="6 4"' if is_proj_panel else ""
            parts.append(f'<line x1="{xp(i-1):.1f}" y1="{yp(sub_pts[i-1][1]):.1f}" x2="{xp(i):.1f}" y2="{yp(v1):.1f}" stroke="{accent}" stroke-width="2.6"{dash}/>')
        for i, (yr, val) in enumerate(sub_pts):
            cx, cy = xp(i), yp(val)
            tip = f'Inflación IPC · {yr} ({nature_es(yr)}): {fmt_num(val)} %'
            if yr == 2025:
                parts.append(f'<rect x="{cx-4.5:.1f}" y="{cy-4.5:.1f}" width="9" height="9" transform="rotate(45 {cx:.1f} {cy:.1f})" fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"><title>{escape(tip)}</title></rect>')
            else:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{"#FFFFFF" if is_proj_panel else accent}" stroke="{accent}" stroke-width="1.9"><title>{escape(tip)}</title></circle>')
            if (not is_proj_panel) or i in (0, 2, 4, 6, 8, 11):
                lbl = "2025 E" if yr == 2025 else str(yr)
                parts.append(f'<text x="{cx:.1f}" y="{bottom + 20}" font-family="{SANS}" font-size="11" fill="{MUTED}" text-anchor="middle">{lbl}</text>')
            if yr in (2019, 2024, 2025, 2027, 2036):
                dy = -10 if cy > top + 20 else 16
                anc = "start" if yr in (2019, 2025) else ("end" if yr in (2024, 2036) else "middle")
                parts.append(f'<text x="{cx:.1f}" y="{cy + dy:.1f}" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{accent}" text-anchor="{anc}">{fmt_num(val)}%</text>')

    draw_panel(hist, 68, 352, "Panel A · Tramo histórico (2019–2024)", NAVY, False)
    parts.append(f'<line x1="388" y1="16" x2="388" y2="294" stroke="{LINE}" stroke-dasharray="3 3"/>')
    draw_panel(proj, 452, 796, "Panel B · Estimación 2025 y proyección (2026–2036)", TEAL, True)
    parts.append("</svg>")
    return "\n".join(parts)


def render_fiscal_comp_usd_svg():
    # Verified values from Tabla 28 (p. 93): 2025 E vs 2036 P
    items = [
        ("IVA", SERIES["vat_usd"]),
        ("Aranceles de importación", SERIES["tariff_usd"]),
        ("Impuesto sobre la renta (ISLR)", SERIES["income_usd"]),
        ("Otros ingresos no hidroc.", SERIES["other_usd"]),
    ]
    w, h = 820, 275
    left, right = 235, 760
    max_v = 20.0
    parts = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Composición de ingresos no hidrocarburíferos en USD MMM eq.: 2025 estimado frente a 2036 proyectado">',
        '<title>Composición fiscal no hidrocarburífera: 2025 E vs. 2036 P (USD MMM eq.)</title>',
    ]
    for tick in (0, 5, 10, 15, 20):
        tx = left + tick * (right - left) / max_v
        parts.append(f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="24" y2="235" stroke="{"#667587" if tick == 0 else "#e2e6ec"}"/>')
        parts.append(f'<text x="{tx:.1f}" y="254" font-family="{SANS}" font-size="11.5" fill="{MUTED}" text-anchor="middle">{tick}</text>')
    parts.append(f'<text x="{right}" y="269" font-family="{SANS}" font-size="11" fill="{MUTED}" text-anchor="end">Miles de millones de USD equivalentes</text>')

    y = 38
    for label, s in items:
        pts = dict(s["points"])
        v25, v36 = pts[2025], pts[2036]
        w25 = v25 * (right - left) / max_v
        w36 = v36 * (right - left) / max_v
        parts.append(f'<text x="{left - 12}" y="{y + 22}" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="end">{escape(label)}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{w25:.1f}" height="17" fill="{NAVY}"><title>{escape(label)} · 2025 E: {fmt_num(v25)} USD MMM eq.</title></rect>')
        parts.append(f'<text x="{left + w25 + 7:.1f}" y="{y + 13}" font-family="{SANS}" font-size="12" font-weight="700" fill="{NAVY}">{fmt_num(v25)} (2025 E)</text>')
        parts.append(f'<rect x="{left}" y="{y + 20}" width="{w36:.1f}" height="17" fill="{TEAL}"><title>{escape(label)} · 2036 P: {fmt_num(v36)} USD MMM eq.</title></rect>')
        parts.append(f'<text x="{left + w36 + 7:.1f}" y="{y + 33}" font-family="{SANS}" font-size="12" font-weight="700" fill="{TEAL}">{fmt_num(v36)} (2036 P)</text>')
        y += 50
    parts.append("</svg>")
    return "\n".join(parts)


def render_enfoque4_digital_svg():
    # Verified Enfoque 4 figures (p. 27, lines 691-693) with separate denominators!
    rows = [
        ("Tasa de bancarización (cierre 2025)", 95, "Universo: acceso bancario, billeteras y Plataforma Patria", NAVY),
        ("Transacciones bancarias digitales (2025)", 98, "Universo: total de transacciones bancarias del período", TEAL),
        ("Operaciones de pago en efectivo", 11, "Universo: total de operaciones de pago (en Bs y USD)", RED),
    ]
    w, h = 820, 240
    left, right = 310, 745
    parts = [
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Indicadores de digitalización del Enfoque 4 con denominadores separados: 95 %, 98 % y 11 %">',
        '<title>Indicadores de bancarización y pagos digitales (Enfoque 4, 2025)</title>',
    ]
    for tick in (0, 25, 50, 75, 100):
        tx = left + tick * (right - left) / 100.0
        parts.append(f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="18" y2="205" stroke="{"#667587" if tick == 0 else "#e2e6ec"}"/>')
        parts.append(f'<text x="{tx:.1f}" y="223" font-family="{SANS}" font-size="11.5" fill="{MUTED}" text-anchor="middle">{tick} %</text>')
    y = 32
    for label, pct, univ, col in rows:
        bw = pct * (right - left) / 100.0
        parts.append(f'<text x="{left - 14}" y="{y + 16}" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}" text-anchor="end">{escape(label)}</text>')
        parts.append(f'<text x="{left - 14}" y="{y + 33}" font-family="{SANS}" font-size="11.2" fill="{MUTED}" text-anchor="end">{escape(univ)}</text>')
        parts.append(f'<rect x="{left}" y="{y + 4}" width="{right - left}" height="24" fill="#f3f4f6"/>')
        parts.append(f'<rect x="{left}" y="{y + 4}" width="{bw:.1f}" height="24" fill="{col}"><title>{escape(label)}: {pct} % ({escape(univ)})</title></rect>')
        parts.append(f'<text x="{left + bw + 8:.1f}" y="{y + 21}" font-family="{SERIF}" font-size="16" font-weight="600" fill="{col}">{pct} %</text>')
        y += 60
    parts.append("</svg>")
    return "\n".join(parts)


def render_chart_figure(spec, fig_code):
    if spec == "enfoque4_digital":
        svg = render_enfoque4_digital_svg()
        return f'''<figure class="chapter-figure">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · Indicadores digitales</span>
<h3>Bancarización y digitalización de pagos (denominadores separados)</h3>
<p class="figure-unit">Porcentajes reportados en 2025 · Cada barra responde a un universo distinto</p></div>
<span class="figure-nature-badge">Dato oficial reportado</span></div>
<div class="figure-media">{svg}</div>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>Presenta los tres indicadores de acceso bancario y canales de pago reportados en el Enfoque 4 del Plan Venezuela Renace.</dd></div>
<div><dt>Claves de lectura</dt><dd>Los porcentajes no son aditivos ni complementarios: 95 % mide acceso bancario, 98 % se restringe a transacciones bancarias y 11 % corresponde al total de operaciones de pago.</dd></div>
<div><dt>Implicación económica e institucional</dt><dd>La alta digitalización genera trazabilidad potencial, pero el Plan advierte una integración aún limitada entre las redes de pago y el SENIAT.</dd></div>
<div><dt>Fuente</dt><dd>Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), Enfoque 4, p. 27, líneas 691–693.</dd></div>
<div><dt>Naturaleza</dt><dd>Cifras reportadas en documento oficial (2025).</dd></div>
</dl></figcaption></figure>'''

    if spec == "fiscal_comp_usd":
        svg = render_fiscal_comp_usd_svg()
        return f'''<figure class="chapter-figure">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · Composición fiscal</span>
<h3>Ingresos distintos de hidrocarburos por partida: 2025 E frente a 2036 P</h3>
<p class="figure-unit">Miles de millones de USD equivalentes · Gobierno central</p></div>
<span class="figure-nature-badge">Estimación y proyección oficial</span></div>
<div class="figure-media">{svg}</div>
<ul class="chart-legend" aria-label="Leyenda">
<li><i class="swatch" style="background:{NAVY};height:10px"></i>Estimación oficial 2025</li>
<li><i class="swatch" style="background:{TEAL};height:10px"></i>Proyección oficial 2036</li></ul>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>Compara la magnitud en dólares equivalentes de las cuatro partidas que componen los ingresos no hidrocarburíferos del Gobierno central.</dd></div>
<div><dt>Claves de lectura</dt><dd>Todas las barras parten de cero. El IVA pasa de 3,9 a 18,9 USD MMM eq., aranceles de 2,1 a 10,5, ISLR de 1,7 a 9,4 y Otros de 3,2 a 6,0.</dd></div>
<div><dt>Implicación económica e institucional</dt><dd>El escenario del Plan descansa en una expansión simultánea de las bases de consumo, renta e importaciones, sin que ello certifique alícuotas específicas.</dd></div>
<div><dt>Fuente</dt><dd>Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tabla 28, p. 93, líneas 2473–2476.</dd></div>
<div><dt>Naturaleza</dt><dd>Estimación oficial (2025) y proyección oficial (2036).</dd></div>
</dl><div class="figure-actions"><a href="../datos.html?serie=vat_usd">Explorar series en el Atlas económico ↗</a></div></figcaption></figure>'''

    if spec == "inflation":
        d = SERIES["inflation"]
        svg = render_inflation_dual_svg()
        rows_html = "".join(
            f'<tr><th scope="row">{yr}</th><td>{nature_es(yr)}</td><td>{fmt_num(val)} %</td></tr>'
            for yr, val in d["points"]
        )
        return f'''<figure class="chapter-figure">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · Trayectoria monetaria</span>
<h3>{escape(d["name"])} (2019–2036)</h3>
<p class="figure-unit">{escape(d["unit"])} · Doble escala para distinguir desinflación histórica y proyectada</p></div>
<span class="figure-nature-badge">Histórico · Est. 2025 · Proy. 2026–2036</span></div>
<div class="figure-media">{svg}</div>
<ul class="chart-legend" aria-label="Leyenda">
<li><i class="swatch" style="background:{NAVY}"></i>Histórico (2019–2024)</li>
<li><i class="swatch-diamond"></i>Estimación oficial 2025</li>
<li><i class="swatch-dashed"></i>Proyección oficial (2026–2036)</li></ul>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>Muestra la evolución anual de la inflación IPC al cierre del período en dos paneles con escalas independientes para preservar la legibilidad del tramo proyectado.</dd></div>
<div><dt>Claves de lectura</dt><dd>El Panel A muestra la desaceleración desde 9.585 % (2019) hasta 48 % (2024). El Panel B recoge el repunte estimado de 2025 (475 %) y la estabilización proyectada hacia 24 % desde 2031.</dd></div>
<div><dt>Implicación económica e institucional</dt><dd>Una menor inflación reduciría la erosión nominal de las escalas fiscales, pero esta serie no mide la brecha cambiaria ni determina por sí sola el valor legal de la Unidad Tributaria.</dd></div>
<div><dt>Fuente</dt><dd>Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tabla 27, p. 92, línea {d["line"]}.</dd></div>
<div><dt>Naturaleza</dt><dd>Datos históricos (2019–2024), estimación oficial (2025) y proyecciones oficiales (2026–2036).</dd></div>
</dl>
<div class="figure-actions"><a href="../datos.html?serie=inflation">Explorar y descargar en el Atlas económico ↗</a></div>
<details class="figure-data-details"><summary>Consultar tabla completa de valores (2019–2036)</summary>
<div class="table-scroll"><table><thead><tr><th>Año</th><th>Naturaleza</th><th>Inflación IPC (%)</th></tr></thead><tbody>{rows_html}</tbody></table></div></details>
</figcaption></figure>'''

    if "," in spec:
        keys = [k.strip() for k in spec.split(",")]
        svg = render_multi_series_svg(keys)
        first = SERIES[keys[0]]
        titles = ", ".join(SERIES[k]["name"] for k in keys)
        palette = [NAVY, TEAL, RED, "#7A5C18"]
        legend_items = "".join(
            f'<li><i class="swatch" style="background:{palette[i % len(palette)]}"></i>{escape(SERIES[k]["name"])}</li>'
            for i, k in enumerate(keys)
        )
        years = [yr for yr, _ in first["points"]]
        dicts = [dict(SERIES[k]["points"]) for k in keys]
        ths = "".join(f"<th>{escape(SERIES[k]['original'])}</th>" for k in keys)
        trs = "".join(
            f"<tr><th scope='row'>{yr}</th><td>{nature_es(yr)}</td>" +
            "".join(f"<td>{fmt_num(dt[yr])}</td>" for dt in dicts) + "</tr>"
            for yr in years
        )
        tables_str = ", ".join(sorted({f'tabla {SERIES[k]["table"]} (p. {SERIES[k]["page"]})' for k in keys}))
        is_imports = any(SERIES[k]["transform"] != "directa" for k in keys)
        extra_read = " Las importaciones se presentan en magnitud positiva (débitos entre paréntesis en la tabla original)." if is_imports else ""
        return f'''<figure class="chapter-figure">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · Comparación estadística</span>
<h3>{escape(titles)}</h3>
<p class="figure-unit">{escape(first["unit"])} · {years[0]}–{years[-1]}</p></div>
<span class="figure-nature-badge">Histórico · Est. 2025 · Proy. 2026–2036</span></div>
<div class="figure-media">{svg}</div>
<ul class="chart-legend" aria-label="Leyenda">{legend_items}<li><i class="swatch-diamond"></i>Estimación 2025</li></ul>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>Compara la trayectoria conjunta de las series seleccionadas en una misma unidad y horizonte temporal ({years[0]}–{years[-1]}).</dd></div>
<div><dt>Claves de lectura</dt><dd>El rombo amarillo marca la estimación de 2025; la franja sombreada separa las proyecciones 2026–2036.{extra_read}</dd></div>
<div><dt>Implicación económica e institucional</dt><dd>Permite contrastar la evolución relativa entre componentes fiscales o comerciales sin mezclar unidades incompatibles.</dd></div>
<div><dt>Fuente</dt><dd>Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), {tables_str}.</dd></div>
<div><dt>Naturaleza</dt><dd>Datos históricos (hasta 2024), estimación oficial (2025) y proyecciones oficiales (2026–2036).</dd></div>
</dl>
<div class="figure-actions"><a href="../datos.html?serie={keys[0]}">Explorar y descargar en el Atlas económico ↗</a></div>
<details class="figure-data-details"><summary>Consultar tabla completa de valores ({years[0]}–{years[-1]})</summary>
<div class="table-scroll"><table><thead><tr><th>Año</th><th>Naturaleza</th>{ths}</tr></thead><tbody>{trs}</tbody></table></div></details>
</figcaption></figure>'''

    # Single series
    d = SERIES[spec]
    svg = render_single_series_svg(spec)
    pts = d["points"]
    y0, v0 = pts[0]
    y1, v1 = pts[-1]
    v25 = dict(pts).get(2025)
    rows_html = "".join(
        f'<tr><th scope="row">{yr}</th><td>{nature_es(yr)}</td><td>{fmt_num(val)}</td></tr>'
        for yr, val in pts
    )
    extra_sign = " En la tabla original las importaciones figuran con signo negativo; aquí se muestra su magnitud positiva." if d["transform"] != "directa" else ""
    implicacion = (
        "Los valores negativos indican déficit y los positivos superávit; el cruce del cero pertenece al escenario proyectado del Plan."
        if min(v for _, v in pts) < 0
        else "Muestra la escala y tendencia previstas en el Plan Venezuela Renace, diferenciando el tramo histórico del proyectado."
    )
    return f'''<figure class="chapter-figure">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · Serie estadística</span>
<h3>{escape(d["name"])}</h3>
<p class="figure-unit">{escape(d["unit"])} · {y0}–{y1}</p></div>
<span class="figure-nature-badge">Histórico · Est. 2025 · Proy. 2026–2036</span></div>
<div class="figure-media">{svg}</div>
<ul class="chart-legend" aria-label="Leyenda">
<li><i class="swatch" style="background:{NAVY}"></i>Histórico (hasta 2024)</li>
<li><i class="swatch-diamond"></i>Estimación oficial 2025</li>
<li><i class="swatch-dashed"></i>Proyección oficial (2026–2036)</li></ul>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>Evolución anual de {escape(d["name"].lower())} expresada en {escape(d["unit"].lower())} entre {y0} y {y1}.</dd></div>
<div><dt>Claves de lectura</dt><dd>Inicia en {fmt_num(v0)} ({y0}), registra {fmt_num(v25)} en la estimación de 2025 y proyecta {fmt_num(v1)} en {y1}.{extra_sign}</dd></div>
<div><dt>Implicación económica e institucional</dt><dd>{implicacion}</dd></div>
<div><dt>Fuente</dt><dd>Elaboración académica a partir del Plan Venezuela Renace (nov. 2026), tabla {d["table"]}, p. {d["page"]}, fila «{escape(d["original"])}» (línea {d["line"]}).</dd></div>
<div><dt>Naturaleza</dt><dd>Datos históricos (hasta 2024), estimación oficial (2025) y proyecciones oficiales (2026–2036).</dd></div>
</dl>
<div class="figure-actions"><a href="../datos.html?serie={spec}">Explorar, comparar y descargar en el Atlas económico ↗</a></div>
<details class="figure-data-details"><summary>Consultar tabla completa de valores ({y0}–{y1})</summary>
<div class="table-scroll"><table><thead><tr><th>Año</th><th>Naturaleza</th><th>{escape(d["unit"])}</th></tr></thead><tbody>{rows_html}</tbody></table></div></details>
</figcaption></figure>'''


def render_diagram_figure(fig_id, fig_code):
    f = FIGURAS[fig_id]
    return f'''<figure class="chapter-figure diagram-figure" id="figura-{fig_id:02}">
<div class="figure-head"><div><span class="eyebrow">Figura {fig_code} · {escape(f["tipo"])}</span>
<h3>{escape(f["titulo"])}</h3></div>
<span class="figure-nature-badge">{escape(f["naturaleza"])}</span></div>
<div class="figure-media"><img src="../assets/figuras/{f["archivo"]}" alt="{escape(f["alt"])}" decoding="async"></div>
<figcaption><dl class="fig-meta">
<div><dt>Descripción</dt><dd>{escape(f["descripcion"])}</dd></div>
<div><dt>Claves de lectura</dt><dd>{escape(f["lectura"])}</dd></div>
<div><dt>Implicación económica o institucional</dt><dd>{escape(f["implicacion"])}</dd></div>
<div><dt>Fuente</dt><dd>{escape(f["fuente"])}</dd></div>
<div><dt>Naturaleza</dt><dd>{escape(f["naturaleza"])}</dd></div>
</dl></figcaption></figure>'''


def render_comp_table(tbl):
    ths = "".join(f'<th scope="col">{escape(h)}</th>' for h in tbl["headers"])
    trs = "".join(
        "<tr>" + "".join(
            f'<th scope="row">{escape(cell)}</th>' if j == 0 else f'<td>{escape(cell)}</td>'
            for j, cell in enumerate(row)
        ) + "</tr>"
        for row in tbl["rows"]
    )
    return f'''<section class="comp-table-block" aria-labelledby="tbl-{tbl["id"].lower().replace(" ", "-").replace(".", "-")}">
<span class="eyebrow">{escape(tbl["id"])} · Síntesis comparativa</span>
<h3 id="tbl-{tbl["id"].lower().replace(" ", "-").replace(".", "-")}">{escape(tbl["titulo"])}</h3>
<div class="table-scroll"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>
<p class="comp-table-note">{escape(tbl["nota"])}</p></section>'''


def build_chapter(i):
    cap = CAPITULOS[i - 1]
    meta = INDICE[i - 1]
    num_str = f"{i:02}"
    next_time = INDICE[i]["tiempo"] if i < 10 else "24:58"
    time_range = f"{meta['tiempo']}–{next_time}"

    # Sidebar
    side_items = []
    for j, m in enumerate(INDICE, 1):
        curr = ' aria-current="page"' if j == i else ""
        side_items.append(
            f'<li><a{curr} href="{j:02}.html"><span class="sidebar-num">{j:02}</span><span>{escape(m["tema"])}</span></a></li>'
        )
    sidebar = f'''<aside class="sidebar" aria-label="Índice de capítulos">
<details class="sidebar-drawer" open>
<summary><span>Diez capítulos · Cap. {num_str}</span><span class="sidebar-toggle-hint">Abrir / cerrar ▾</span></summary>
<ol class="sidebar-list">{"".join(side_items)}</ol>
<div class="sidebar-actions">
<a href="../index.html?t={meta["segundos"]}#entrevista">▶ Escuchar desde {meta["tiempo"]}</a>
<a href="../datos.html">↗ Explorador estadístico</a>
<a href="../buscar.html">↗ Buscar en la investigación</a>
</div></details></aside>'''

    # Quotes
    quotes_html = []
    for ts, text, tag in cap["citas"]:
        sec = ts_to_sec(ts)
        quotes_html.append(
            f'<blockquote class="editorial-quote"><p>«{escape(text)}»</p>'
            f'<cite><span class="quote-tag">{escape(tag)}</span><span>Ing. Román Maniglia · 02/12/2026</span>'
            f'<a href="../index.html?t={sec}#entrevista">Reproducir en {ts} ↗</a>'
            f'<a href="{ORIGINAL_YT}&amp;t={sec}s" rel="noopener" target="_blank">YouTube ({ts}) ↗</a></cite></blockquote>'
        )
    quotes_section = f'<div class="quotes-strip">{"".join(quotes_html)}</div>' if quotes_html else ""

    # Interleave analysis sections with charts & diagrams
    fig_counter = 1
    visuals = []
    for g in cap.get("graficas", []):
        visuals.append(render_chart_figure(g, f"{num_str}.{fig_counter}"))
        fig_counter += 1
    for fid in cap.get("figuras", []):
        visuals.append(render_diagram_figure(fid, f"{num_str}.{fig_counter}"))
        fig_counter += 1

    body_blocks = []
    anal_list = cap["analisis"]
    v_idx = 0
    for a_idx, (heading, paragraph) in enumerate(anal_list):
        if isinstance(paragraph, list):
            p_html = "".join(f"<p>{escape(p)}</p>" for p in paragraph)
        else:
            p_html = f"<p>{escape(paragraph)}</p>"
        body_blocks.append(
            f'<section class="chapter-section"><h2>{escape(heading)}</h2>{p_html}</section>'
        )
        if v_idx < len(visuals):
            body_blocks.append(visuals[v_idx])
            v_idx += 1
    while v_idx < len(visuals):
        body_blocks.append(visuals[v_idx])
        v_idx += 1

    # Comparative table
    table_html = render_comp_table(cap["tabla_comparativa"]) if cap.get("tabla_comparativa") else ""

    # Turns from cobertura.csv
    cap_turns = [r for r in COBERTURA if r["capitulo"] == num_str]
    turns_items = []
    for row in cap_turns:
        sec = ts_to_sec(row["inicio_turno"])
        turns_items.append(
            f'<li id="turno-{sec}"><span class="turn-time">{escape(row["inicio_turno"])}</span>'
            f'<span class="turn-voice">{escape(row["voz"])}</span>'
            f'<div><span class="turn-kind">{escape(row["naturaleza"])}</span>{escape(row["pasaje"])}</div>'
            f'<div class="turn-links"><a href="../index.html?t={sec}#entrevista">Reproductor</a>'
            f'<a href="{escape(row["entrevista"])}" rel="noopener" target="_blank">YouTube ↗</a></div></li>'
        )
    turns_html = f'''<section class="turns-block" aria-labelledby="turnos-titulo">
<span class="eyebrow">Cobertura documental de la entrevista</span>
<h2 id="turnos-titulo">Turnos de habla indexados ({time_range})</h2>
<ol class="turns-list">{"".join(turns_items)}</ol></section>'''

    # Questions, conclusions, references
    q_items = "".join(f"<li>{escape(q)}</li>" for q in cap["preguntas"])
    c_items = "".join(f"<li>{escape(c)}</li>" for c in cap["conclusiones"])
    r_items = "".join(f"<li>{escape(r)}</li>" for r in cap["referencias"])

    # Related chapters
    rel_items = []
    for rid in cap["relacionadas"]:
        rm = INDICE[rid - 1]
        rc = CAPITULOS[rid - 1]
        rel_items.append(
            f'<li><a href="{rid:02}.html"><small>Capítulo {rid:02} · {escape(rm["tema"])}</small>'
            f'<strong>{escape(rc["mancheta"])}</strong></a></li>'
        )

    prev_link = f'<a href="{i-1:02}.html">← Capítulo {i-1:02}: {escape(INDICE[i-2]["tema"])}</a>' if i > 1 else '<a href="../index.html">← Volver a la portada</a>'
    next_link = f'<a href="{i+1:02}.html">Capítulo {i+1:02}: {escape(INDICE[i]["tema"])} →</a>' if i < 10 else '<a href="../datos.html">Explorar el Atlas económico →</a>'

    main_html = f'''<main id="contenido" class="wrap chapter-layout">
{sidebar}
<article class="chapter">
<header class="chapter-header">
<div class="chapter-meta">
<span class="eyebrow"><span class="signal"></span> Capítulo {num_str} <span class="thin">/</span> {escape(meta["tema"])}</span>
<a class="chapter-time-pill" href="../index.html?t={meta["segundos"]}#entrevista">▶ Minuto {time_range}</a>
</div>
<h1>{escape(cap["mancheta"])}</h1>
<p class="chapter-canonical"><strong>Sección canónica de la entrevista ({meta["tiempo"]}):</strong> {escape(meta["titulo"])}</p>
<p class="chapter-lead">{escape(cap["introduccion"])}</p>
</header>

{quotes_section}

<section class="context-band" aria-label="Contexto institucional y programático">
<div class="context-cell plan"><span class="eyebrow">Plan Venezuela Renace</span><p>{escape(cap["programa"])}</p><span class="context-ref">{escape(cap["referencia"])}</span></div>
<div class="context-cell presidencia"><span class="eyebrow">Orientación presidencial</span><p>{escape(cap["orientacion"])}</p><span class="context-ref">{escape(cap["referencia_orientacion"])}</span></div>
<div class="context-cell academia"><span class="eyebrow">Lectura académica · ENAHP–IUT</span><p>{escape(cap.get("lectura_academica", ""))}</p><span class="context-ref">Corte documental: 06/12/2026</span></div>
</section>

{"".join(body_blocks)}

{table_html}

<section class="implications-grid" aria-label="Implicaciones institucionales y formativas">
<div class="implication-box"><span class="eyebrow">Gestión institucional</span><h3>Implicaciones para la administración</h3><p>{escape(cap["gestion"])}</p></div>
<div class="implication-box pnf"><span class="eyebrow">Perfil profesional · ENAHP–IUT</span><h3>Implicaciones para el fiscal y el PNF</h3><p>{escape(cap["formacion"])}</p></div>
</section>

<section class="eval-box" aria-labelledby="eval-titulo">
<span class="eyebrow">Control analítico y docente</span>
<h2 id="eval-titulo">Preguntas de evaluación</h2>
<ol class="eval-list">{q_items}</ol>
</section>

<section class="conclusion-box" aria-labelledby="conc-titulo">
<span class="eyebrow">Síntesis del capítulo</span>
<h2 id="conc-titulo">Conclusiones parciales</h2>
<ul>{c_items}</ul>
</section>

{turns_html}

<section class="refs-block" aria-labelledby="refs-titulo">
<h2 id="refs-titulo">Referencias documentales</h2>
<ul>{r_items}</ul>
</section>

<section class="related-strip" aria-labelledby="rel-titulo">
<span class="eyebrow">Continuidad temática</span>
<h2 id="rel-titulo">Capítulos relacionados</h2>
<ul class="related-links">{"".join(rel_items)}</ul>
</section>

<nav class="pager" aria-label="Navegación entre capítulos">{prev_link}{next_link}</nav>
</article>
</main>'''

    doc = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Capítulo {num_str}: {escape(meta["tema"])} | SENIAT 2036</title>
<meta name="description" content="{escape(cap["mancheta"] + ". " + meta["titulo"], quote=True)}">
<link rel="stylesheet" href="../assets/site.css">
<link rel="stylesheet" href="../assets/capitulo.css">
<script defer src="../assets/site.js"></script></head><body>
{main_html}
</body></html>'''
    (OUT_DIR / f"{num_str}.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    for idx in range(1, 11):
        build_chapter(idx)
    print("OK: 10 capítulos HTML generados en site/capitulos/01.html..10.html")
