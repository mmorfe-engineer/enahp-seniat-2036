"""Auditoría estática, estructural, científica y de privacidad para SENIAT 2036 (R3)."""
import csv
import hashlib
import json
import os
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
CONTEXT = Path(os.environ.get("ENAHP_CONTEXT", ROOT.parent / "enahp-seniat-2036-context"))


class HTMLAuditor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.figures = 0
        self.captions = 0
        self.imgs = []
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "figure":
            self.figures += 1
        elif tag == "figcaption":
            self.captions += 1
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            self.imgs.append(a)
        for key in ("href", "src"):
            if key in a:
                self.links.append((tag, key, a[key]))


def main():
    # 1. Páginas HTML esperadas (15 en total)
    html_files = sorted(SITE.rglob("*.html"))
    rel_html = {p.relative_to(SITE).as_posix() for p in html_files}
    expected_html = {
        "index.html", "datos.html", "biblioteca.html", "buscar.html", "fuentes.html",
        *(f"capitulos/{i:02}.html" for i in range(1, 11)),
    }
    assert rel_html == expected_html, f"Conjunto HTML inesperado: {rel_html ^ expected_html}"

    parsed = {}
    total_figures = 0
    for p in html_files:
        text = p.read_text(encoding="utf-8")
        aud = HTMLAuditor()
        aud.feed(text)
        parsed[p.resolve()] = aud
        assert aud.h1_count == 1, f"{p}: esperaba exactamente 1 <h1>, encontró {aud.h1_count}"
        assert aud.figures == aud.captions, f"{p}: figures={aud.figures} != captions={aud.captions}"
        total_figures += aud.figures

        # Logotipos originales y orden de autoría
        for logo in ("enahp.webp", "seniat.webp", "venezuela-renace.jpg"):
            assert logo in text, f"{p}: falta logotipo {logo}"
        pos_naranjo = text.find("Dr. Félix Naranjo Flores")
        pos_morfe = text.find("Martin Morfe .°.")
        assert 0 < pos_naranjo < pos_morfe, f"{p}: orden de autoría incorrecto"
        assert "Ministerio del Poder Popular de Economía y Finanzas" in text, f"{p}: falta adscripción institucional"
        for og in ('property="og:title"', 'property="og:description"', 'property="og:image"', 'name="twitter:card"', 'rel="canonical"'):
            assert og in text, f"{p}: falta metadato social/SEO {og}"
        for img in aud.imgs:
            assert img.get("alt") is not None and img.get("alt").strip(), f"{p}: imagen sin alt ({img})"

    # 2. Enlaces internos y anclas
    checked_links = 0
    for p, aud in parsed.items():
        for tag, attr, link in aud.links:
            if not link or link.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            u = urlsplit(link)
            if u.scheme or u.netloc:
                continue
            assert not u.path.startswith("/"), f"{p}: ruta absoluta no compatible con subruta GitHub Pages: {link}"
            dest = (p.parent / unquote(u.path)).resolve() if u.path else p
            assert dest.exists(), f"{p}: enlace roto -> {link} ({dest})"
            if u.fragment and dest in parsed:
                assert u.fragment in parsed[dest].ids, f"{p}: ancla #{u.fragment} inexistente en {dest.name}"
            checked_links += 1

    # 3. Cobertura de entrevista (41 turnos) y anclas en capítulos
    with (SITE / "datos/cobertura.csv").open(encoding="utf-8", newline="") as fh:
        cobertura = list(csv.DictReader(fh))
    assert len(cobertura) == 41, f"Esperados 41 turnos en cobertura.csv, encontrados {len(cobertura)}"
    for row in cobertura:
        u = urlsplit(row["ubicacion"])
        dest = (SITE / u.path).resolve()
        assert dest in parsed, f"cobertura.csv apunta a página inexistente: {row['ubicacion']}"
        assert u.fragment in parsed[dest].ids, f"cobertura.csv ancla #{u.fragment} faltante en {dest.name}"

    # 4. Matriz de afirmaciones y evidencias
    with (SITE / "datos/afirmaciones.csv").open(encoding="utf-8", newline="") as fh:
        afirmaciones = list(csv.DictReader(fh))
    assert len(afirmaciones) >= 35, f"Pocas afirmaciones: {len(afirmaciones)}"
    assert {r["capitulo"] for r in afirmaciones} == {f"{i:02}" for i in range(1, 11)}, "Faltan capítulos en afirmaciones.csv"

    # 5. Inventario vectorial (19 diagramas + 20 iconos)
    fig_meta = json.loads((ROOT / "design/figuras.json").read_text(encoding="utf-8"))
    assert len(fig_meta) == 19, f"Esperados 19 diagramas, encontrados {len(fig_meta)}"
    svg_figs = sorted((SITE / "assets/figuras").glob("*.svg"))
    assert len(svg_figs) == 19, f"Esperados 19 archivos SVG en figuras/, encontrados {len(svg_figs)}"
    for svg in svg_figs:
        tree = ET.parse(svg)
        root_el = tree.getroot()
        assert root_el.tag.endswith("svg"), f"SVG inválido: {svg}"
        assert any(el.tag.endswith("title") for el in root_el), f"SVG sin <title>: {svg}"

    icon_meta = json.loads((ROOT / "design/iconos.json").read_text(encoding="utf-8"))
    svg_icons = sorted((SITE / "assets/iconos").glob("*.svg"))
    assert len(svg_icons) == icon_meta["total"] == 20, f"Iconos SVG: {len(svg_icons)}"
    for svg in svg_icons:
        tree = ET.parse(svg)
        assert tree.getroot().tag.endswith("svg")

    # 6. Índice de búsqueda completo
    busqueda = json.loads((SITE / "datos/busqueda.json").read_text(encoding="utf-8"))
    assert len(busqueda) == 13, f"Esperados 13 registros en busqueda.json, encontrados {len(busqueda)}"

    # 7. Privacidad y exclusión de archivos prohibidos en site/
    forbidden_ext = {".pdf", ".pptx", ".ppt", ".zip", ".env", ".key", ".pem"}
    for f in SITE.rglob("*"):
        if f.is_file():
            assert f.suffix.lower() not in forbidden_ext, f"Archivo prohibido en site/: {f}"
            assert "FUENTES_PRIVADAS" not in f.as_posix(), f"Ruta privada en site/: {f}"

    # 8. Controles de regresión Adenda R3.1 (OBS-07, OBS-08, OBS-09)
    cap01_html = (SITE / "capitulos/01.html").read_text(encoding="utf-8")
    assert "La conductora de Noticias Venevisión" not in cap01_html, "Regresión OBS-07 en Cap. 01"
    cap10_html = (SITE / "capitulos/10.html").read_text(encoding="utf-8")
    assert "El desempeño puede evaluarse con un caso documentado" not in cap10_html, "Regresión OBS-09 en Cap. 10"
    assert "Una agenda formativa con criterios de desempeño" not in cap10_html, "Regresión OBS-09 mancheta en Cap. 10"
    assert "El fortalecimiento institucional exige nuevas competencias profesionales" in cap10_html, "Falta mancheta OBS-09 en Cap. 10"
    fig12_svg = (SITE / "assets/figuras/12-discrepancias.svg").read_text(encoding="utf-8")
    assert "Orientación metodológica para el PNF" in fig12_svg, "Falta ajuste OBS-08 en 12-discrepancias.svg"
    assert "Criterio metodológico del PNF" not in fig12_svg, "Regresión OBS-08 en 12-discrepancias.svg"

    # 9. Cotejo contra fuentes privadas si el directorio hermano está presente
    transcript = CONTEXT / "02_FUENTES_PRIVADAS/transcripcion_maniglia.md"
    if transcript.exists():
        t_text = transcript.read_text(encoding="utf-8")
        caps = json.loads((ROOT / "editorial/capitulos.json").read_text(encoding="utf-8"))
        for idx, cap in enumerate(caps, 1):
            for ts, quote, _ in cap["citas"]:
                assert quote in t_text, f"Cita Cap {idx:02} ({ts}) no literal: {quote}"
        # Logos idénticos byte a byte a la base R2
        base_assets = CONTEXT / "03_BASE_WEB/site/assets"
        for logo in ("enahp.webp", "seniat.webp", "venezuela-renace.jpg"):
            h_site = hashlib.sha256((SITE / "assets" / logo).read_bytes()).hexdigest()
            h_orig = hashlib.sha256((base_assets / logo).read_bytes()).hexdigest()
            assert h_site == h_orig, f"Logotipo alterado: {logo}"

    print(
        f"PASS check.py: {len(html_files)} páginas HTML, {total_figures} figuras con leyenda, "
        f"{checked_links} enlaces/anclas internos, {len(cobertura)} turnos de entrevista, "
        f"{len(afirmaciones)} afirmaciones verificadas, {len(svg_figs)} diagramas SVG, "
        f"{len(svg_icons)} iconos SVG, 0 archivos privados en site/."
    )


if __name__ == "__main__":
    main()
