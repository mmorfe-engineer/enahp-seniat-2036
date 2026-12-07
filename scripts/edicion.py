"""Componer cabeceras y pies estáticos, índice audiovisual y buscador documental."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ORIGINAL = "https://www.youtube.com/watch?v=LJ_hK7-59F0"
CHAPTERS = json.loads((SITE / "datos/indice.json").read_text())
NAV = [
    ("Portada", "index.html"), ("Investigación", "index.html#capitulos"),
    ("Entrevista", "index.html#entrevista"), ("Fiscal asesor", "capitulos/07.html"),
    ("Atlas económico", "datos.html"), ("Biblioteca", "biblioteca.html"),
    ("Metodología", "fuentes.html"),
]


SITE_URL = "https://mmorfe-engineer.github.io/enahp-seniat-2036/"
OG_IMAGE = SITE_URL + "assets/og-seniat-2036.png"


def shell(body, name, title, description, additional=""):
    prefix = "../" if "/" in name else ""
    canonical = SITE_URL + ("" if name == "index.html" else name)
    full_title = f"{title} | SENIAT 2036"
    nav = "".join('<a' + (' aria-current="page"' if name == url else '') +
                  f' href="{prefix}{url}">{label}</a>' for label, url in NAV)
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(full_title)}</title><meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#F9F8F4"><link rel="canonical" href="{escape(canonical, quote=True)}">
<meta property="og:type" content="{'website' if name == 'index.html' else 'article'}">
<meta property="og:locale" content="es_VE"><meta property="og:site_name" content="ENAHP–IUT | SENIAT 2036">
<meta property="og:title" content="{escape(full_title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{escape(canonical, quote=True)}">
<meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ENAHP–IUT | SENIAT 2036 — La nueva arquitectura tributaria y aduanera de Venezuela">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(full_title, quote=True)}">
<meta name="twitter:description" content="{escape(description, quote=True)}"><meta name="twitter:image" content="{OG_IMAGE}">
<link rel="preload" href="{prefix}assets/tipos/source-sans-3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/tipos/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css">
{additional}<script defer src="{prefix}assets/site.js"></script></head><body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top"><div class="wrap masthead">
<a class="mast-identity" href="{prefix}index.html"><img class="enahp" src="{prefix}assets/enahp.webp" alt="ENAHP–IUT" width="99" height="50" decoding="async"><span>SENIAT <i>2036</i><small>Investigación en ciencias fiscales</small></span></a>
<div class="partner-logos"><img src="{prefix}assets/seniat.webp" alt="SENIAT" width="62" height="56" decoding="async"><img src="{prefix}assets/venezuela-renace.jpg" alt="Venezuela Renace" width="83" height="56" decoding="async"></div></div>
<div class="nav-rule"><nav class="wrap topnav" aria-label="Navegación principal">{nav}<a class="nav-search" href="{prefix}buscar.html"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="6.2"/><path d="m15 15 6 6"/></svg>Buscar</a></nav></div></header>
{body}
<footer class="footer"><div class="wrap"><div class="footgrid"><div><strong class="footbrand">SENIAT <i>2036</i></strong><p>Investigación académica en ciencias fiscales</p></div>
<div><b>Dr. Félix Naranjo Flores</b><p>Director General de la ENAHP–IUT</p></div>
<div><b>Martin Morfe .°.</b><p>Planificación, Gestión y Desarrollo de Proyectos<br>Autor, investigador y desarrollador de la plataforma</p></div></div>
<div class="footbase"><p>Escuela Nacional de Administración y Hacienda Pública — Instituto Universitario de Tecnología<br>Ministerio del Poder Popular de Economía y Finanzas</p>
<nav aria-label="Navegación documental"><a href="{prefix}fuentes.html">Metodología</a> · <a href="{prefix}biblioteca.html">Biblioteca</a></nav></div>
<small>Edición académica independiente del portal oficial del SENIAT. Corte documental del 6 de diciembre de 2026.</small></div></footer>
</body></html>'''


def chapters(kind):
    items = []
    for i, ch in enumerate(CHAPTERS, 1):
        link = f'capitulos/{i:02}.html'
        if kind == 'video':
            items.append(f'<li><a data-time="{ch["segundos"]}" href="{ORIGINAL}&amp;t={ch["segundos"]}s"><time>{ch["tiempo"]}</time> <span>{ch["tema"]}</span><span class="sr-only"> (reproducir entrevista)</span></a><a class="audio-read" aria-label="Leer capítulo {i}" href="{link}">Leer ↗</a></li>')
        else:
            items.append(f'<li><a href="{link}"><span class="ordinal">{i:02}</span><div><small>{ch["tema"]} · {ch["tiempo"]}</small><h3>{ch["titulo"]}</h3></div><span aria-hidden="true">↗</span></a></li>')
    return '\n'.join(items)


class SearchText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.active = True

    def handle_endtag(self, tag):
        if tag == "main":
            self.active = False

    def handle_data(self, data):
        if self.active and data.strip():
            self.text.append(data.strip())


def build():
    for file in sorted(SITE.rglob("*.html")):
        name = file.relative_to(SITE).as_posix()
        html = file.read_text()
        body = re.search(r'<main\b.*?</main>', html, re.S | re.I)[0]
        body = re.sub(r'<main\b(?![^>]*\bid=)', '<main id="contenido"', body, count=1)
        if 'id="contenido"' not in body and "id='contenido'" not in body:
            body = re.sub(r'(<main\b[^>]*>)', r'\1<span id="contenido" tabindex="-1"></span>', body, count=1)
        head = html.split('</head>')[0]
        additional = []
        for tag in re.findall(r'<link\b[^>]*>|<script\b[^>]*>.*?</script>', head, re.S):
            if not any(x in tag for x in ('assets/site.css','assets/site.js')):
                additional.append(tag)
        title = re.search(r'<title>(.*?)</title>', head, re.S)[1].split(' | ')[0]
        from html import unescape
        description = next((v for attrs in re.findall(r'<meta\b([^>]+)>',head)
                            if 'description' in attrs for v in re.findall(r'content="([^"]*)"',attrs)), title)
        file.write_text(shell(body,name,unescape(title),unescape(description),"\n".join(additional)))
    records = []
    for i, chapter in enumerate(CHAPTERS, 1):
        path = f'capitulos/{i:02}.html'
        if (SITE / path).exists():
            parser = SearchText()
            html = (SITE / path).read_text()
            article = re.search(r'<article\b.*?</article>', html, re.S)
            parser.feed('<main>'+article[0]+'</main>' if article else html)
            records.append(dict(ruta=path, titulo=chapter['titulo'], tema=chapter['tema'], texto=" ".join(parser.text)))
    for path, title, topic in [('datos.html','Explorador estadístico','Atlas económico'),('fuentes.html','Fuentes y metodología','Documentación'),('biblioteca.html','Biblioteca documental','Fuentes y descargas')]:
        if (SITE / path).exists():
            parser = SearchText()
            parser.feed((SITE / path).read_text())
            records.append(dict(ruta=path,titulo=title,tema=topic,texto=' '.join(parser.text)))
    (SITE/'datos/busqueda.json').write_text(json.dumps(records, ensure_ascii=False, indent=2)+'\n')


if __name__ == "__main__":
    build()
