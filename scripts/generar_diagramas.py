"""Generador de la biblioteca de 19 diagramas vectoriales editoriales (SVG).
Estándar visual R2/R3: Reuters Graphics / Financial Times / Bloomberg editorial data design.
Todos los diagramas conceptuales declaran explícitamente su naturaleza interpretativa.
"""
from html import escape
import textwrap


def wrap_lines(text, width):
    return textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site/assets/figuras"
OUT.mkdir(parents=True, exist_ok=True)

# Tokens R2
PAPER = "#F9F8F4"
WHITE = "#FFFFFF"
INK = "#17243A"
NAVY = "#27336B"
NAVY_SOFT = "#EEF1F8"
RED = "#B72038"
RED_SOFT = "#FDF0F2"
YELLOW = "#ECC64A"
YELLOW_SOFT = "#FCF7E2"
TEAL = "#167883"
TEAL_SOFT = "#EAF5F6"
LINE = "#C6CCD4"
LINE_SOFT = "#E2E6EC"
MUTED = "#465369"

SERIF = "'Source Serif 4', Georgia, serif"
SANS = "'Source Sans 3', Inter, system-ui, sans-serif"


def svg_wrap(w, h, title, desc, body, kicker="", footer=""):
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(title)}</title>',
        f'<desc id="d">{escape(desc)}</desc>',
        '<defs>'
        f'<marker id="arr-navy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1.5L8.5 5L1 8.5Z" fill="{NAVY}"/></marker>'
        f'<marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1.5L8.5 5L1 8.5Z" fill="{TEAL}"/></marker>'
        f'<marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1.5L8.5 5L1 8.5Z" fill="{RED}"/></marker>'
        f'<marker id="arr-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1.5L8.5 5L1 8.5Z" fill="{MUTED}"/></marker>'
        '</defs>',
        f'<rect width="{w}" height="{h}" fill="{WHITE}"/>',
    ]
    if kicker:
        parts.append(f'<rect x="28" y="22" width="22" height="3.5" fill="{RED}"/>')
        parts.append(
            f'<text x="58" y="28" font-family="{SANS}" font-size="11.5" font-weight="700" '
            f'letter-spacing="1.4" fill="{MUTED}">{escape(kicker.upper())}</text>'
        )
        parts.append(f'<line x1="28" y1="42" x2="{w-28}" y2="42" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(body)
    if footer:
        fy = h - 18
        parts.append(f'<line x1="28" y1="{fy-18}" x2="{w-28}" y2="{fy-18}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(
            f'<text x="28" y="{fy}" font-family="{SANS}" font-size="11.5" fill="{MUTED}">{escape(footer)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def text_lines(x, y, lines, size=13.5, leading=18.5, fill=INK, weight="400", family=SANS, anchor="start"):
    out = []
    for i, ln in enumerate(lines):
        out.append(
            f'<text x="{x}" y="{y + i * leading}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(ln)}</text>'
        )
    return "\n".join(out)


def badge(x, y, label, bg=NAVY_SOFT, fg=NAVY, w=None):
    bw = w if w else max(62, len(label) * 6.8 + 16)
    return (
        f'<rect x="{x}" y="{y}" width="{bw}" height="21" rx="2" fill="{bg}"/>'
        f'<text x="{x + bw/2}" y="{y + 14.2}" font-family="{SANS}" font-size="10.5" font-weight="700" '
        f'letter-spacing="0.7" fill="{fg}" text-anchor="middle">{escape(label.upper())}</text>'
    )


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# 01 — Cuatro planos de la dirección económica y fiscal
def fig01():
    w, h = 860, 440
    layers = [
        ("01", "DIRECCIÓN POLÍTICA", "Ejecutivo Nacional · Presidenta Delcy Rodríguez",
         "Orientación estratégica: reducción de cargas, ampliación de la base y facilitación comercial.",
         "Paráfrasis suministradas (16/08, 08/10, 27/11/2026)", NAVY, NAVY_SOFT),
        ("02", "MARCO ECONÓMICO", "Plan Venezuela Renace 2026–2036",
         "Hoja de ruta macroeconómica: formalización (pol. 1.8), reforma tributaria (2.2) y digitalización (2.3).",
         "Documento integral, nov. 2026 · Tablas 27–30", TEAL, TEAL_SOFT),
        ("03", "LÍNEA DISCURSIVA", "SENIAT · Ing. Román Maniglia",
         "Anuncios de gestión: MODA, interoperabilidad, SENIAT App, fiscal asesor y portal aduanero.",
         "Entrevista Noticias Venevisión, 02/12/2026 (24:58)", RED, RED_SOFT),
        ("04", "LECTURA ACADÉMICA", "ENAHP–IUT · Ciencias Fiscales y PNF",
         "Evaluación económica, trazabilidad de datos, límites normativos y adecuación del perfil profesional.",
         "Investigación y recomendaciones docentes", INK, PAPER),
    ]
    body = []
    y = 58
    for idx, (num, tag, title, desc, ev, accent, bg) in enumerate(layers):
        body.append(f'<rect x="28" y="{y}" width="804" height="74" fill="{bg}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="28" y="{y}" width="6" height="74" fill="{accent}"/>')
        body.append(f'<text x="52" y="{y+46}" font-family="{SERIF}" font-size="26" font-style="italic" fill="{accent}">{num}</text>')
        body.append(badge(96, y + 11, tag, WHITE, accent, 152))
        body.append(f'<text x="260" y="{y+26}" font-family="{SERIF}" font-size="18.5" font-weight="600" fill="{INK}">{escape(title)}</text>')
        body.append(f'<text x="96" y="{y+50}" font-family="{SANS}" font-size="13.5" fill="{INK}">{escape(desc)}</text>')
        body.append(f'<text x="816" y="{y+65}" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{MUTED}" text-anchor="end">{escape(ev)}</text>')
        if idx < 3:
            body.append(f'<line x1="65" y1="{y+74}" x2="65" y2="{y+87}" stroke="{MUTED}" stroke-width="1.6" marker-end="url(#arr-muted)"/>')
        y += 88
    return svg_wrap(
        w, h,
        "Cuatro planos de la dirección económica y fiscal",
        "Arquitectura en cuatro niveles: Ejecutivo Nacional, Plan Venezuela Renace, SENIAT y lectura académica de la ENAHP–IUT.",
        "\n".join(body),
        "Arquitectura conceptual · cuatro planos diferenciados",
        "Diagrama interpretativo ENAHP–IUT · Cada nivel conserva su tipo de evidencia y ámbito de atribución."
    )


# 02 — MODA SENIAT
def fig02():
    w, h = 860, 390
    cols = [
        ("M", "Modernización", "Rediseño del trámite", NAVY, NAVY_SOFT,
         "¿Qué paso sobra?",
         ["Elimina fricciones y requisitos", "redundantes antes de digitalizar.",
          "Ejemplos relatados: vencimiento", "del RIF y duplicidad documental."],
         "Sin rediseño, un trámite digital", "reproduce el costo burocrático."),
        ("D", "Digitalización", "Soporte estructurado", TEAL, TEAL_SOFT,
         "¿Dónde reside el dato?",
         ["Sustituye expedientes en papel", "por registros verificables y",
          "accesibles (facturación digital,", "portal aduanero, SENIAT App)."],
         "Requiere conectividad, respaldo", "y calidad del registro de origen."),
        ("A", "Automatización", "Cruces y agilización", RED, RED_SOFT,
         "¿Qué se puede contrastar?",
         ["Agiliza validación, cruces de", "flujos y detección temprana de",
          "discrepancias para orientar al", "contribuyente con mayor precisión."],
         "Una alerta automática requiere", "criterio humano para interpretarse."),
    ]
    body = []
    cw = 256
    gap = 18
    for i, (ltr, title, sub, acc, bg, q, lines, lim1, lim2) in enumerate(cols):
        x = 28 + i * (cw + gap)
        body.append(f'<rect x="{x}" y="60" width="{cw}" height="282" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="{x}" y="60" width="{cw}" height="6" fill="{acc}"/>')
        body.append(f'<circle cx="{x+34}" cy="98" r="19" fill="{acc}"/>')
        body.append(f'<text x="{x+34}" y="105" font-family="{SERIF}" font-size="21" font-weight="600" fill="{WHITE}" text-anchor="middle">{ltr}</text>')
        body.append(f'<text x="{x+64}" y="95" font-family="{SERIF}" font-size="20" font-weight="600" fill="{INK}">{escape(title)}</text>')
        body.append(f'<text x="{x+64}" y="113" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{MUTED}">{escape(sub)}</text>')
        body.append(f'<rect x="{x+16}" y="132" width="{cw-32}" height="28" fill="{bg}"/>')
        body.append(f'<text x="{x+26}" y="150" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{acc}">{escape(q)}</text>')
        body.append(text_lines(x + 16, 182, lines, size=13.5, leading=19, fill=INK))
        body.append(f'<line x1="{x+16}" y1="274" x2="{x+cw-16}" y2="274" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<text x="{x+16}" y="292" font-family="{SANS}" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="{MUTED}">LÍMITE ANALÍTICO</text>')
        body.append(text_lines(x + 16, 310, [lim1, lim2], size=12.5, leading=16.5, fill=MUTED))
    return svg_wrap(
        w, h,
        "MODA SENIAT: modernizar, digitalizar y automatizar",
        "Tres ejes de MODA SENIAT según la entrevista (00:41) y su lectura analítica en la ENAHP–IUT.",
        "\n".join(body),
        "Trípode operativo · MODA SENIAT (entrevista 00:41)",
        "Síntesis académica ENAHP–IUT · Las definiciones funcionales complementan el enunciado del entrevistado."
    )


# 03 — Ecosistema de interoperabilidad
def fig03():
    w, h = 860, 420
    body = []
    sources = [
        (28, "Sistema Bancario Nacional", "Flujos financieros, puntos de venta y pago móvil (Enfoque 4).", "98 % transacc. bancarias digitales (2025)", NAVY),
        (302, "SAREN y Registros", "Constitución mercantil, titularidad y actos registrales.", "Mencionado en entrevista (01:22 y 01:50)", TEAL),
        (576, "Otras entidades", "Organismos públicos y privados vinculados a la actividad.", "Flujos de información en articulación", MUTED),
    ]
    for x, title, desc, note, col in sources:
        body.append(f'<rect x="{x}" y="62" width="256" height="96" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="{x}" y="62" width="256" height="4" fill="{col}"/>')
        body.append(f'<text x="{x+16}" y="88" font-family="{SERIF}" font-size="17" font-weight="600" fill="{col}">{escape(title)}</text>')
        body.append(text_lines(x + 16, 108, wrap_lines(desc, 35), size=12.5, leading=16.5, fill=INK))
        body.append(f'<text x="{x+16}" y="147" font-family="{SANS}" font-size="11" font-weight="600" fill="{MUTED}">{escape(note)}</text>')
        cx = x + 128
        body.append(f'<path d="M{cx} 158 V186 H430 V206" fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arr-teal)"/>')
        body.append(f'<circle cx="{cx}" cy="158" r="3.5" fill="{TEAL}"/>')

    # Central Hub SENIAT
    body.append(f'<rect x="92" y="210" width="676" height="74" fill="{NAVY_SOFT}" stroke="{NAVY}" stroke-width="1.8"/>')
    body.append(badge(110, 224, "Protocolo conceptual", WHITE, NAVY, 152))
    body.append(f'<text x="276" y="240" font-family="{SERIF}" font-size="19.5" font-weight="600" fill="{NAVY}">SENIAT · Contraste y cruce de información</text>')
    body.append(f'<text x="110" y="268" font-family="{SANS}" font-size="13.2" fill="{INK}">Contrasta declaraciones tributarias frente a flujos financieros y registros para evidenciar diferencias.</text>')

    # Output branches
    body.append(f'<path d="M310 284 V308 H220 V318" fill="none" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')
    body.append(f'<path d="M550 284 V308 H640 V318" fill="none" stroke="{RED}" stroke-width="1.8" marker-end="url(#arr-red)"/>')

    body.append(f'<rect x="28" y="322" width="386" height="54" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1"/>')
    body.append(f'<text x="44" y="344" font-family="{SANS}" font-size="14" font-weight="700" fill="{TEAL}">Coincidencia verificada</text>')
    body.append(f'<text x="44" y="363" font-family="{SANS}" font-size="12.5" fill="{INK}">Trazabilidad del cumplimiento formal sin inspección intrusiva.</text>')

    body.append(f'<rect x="446" y="322" width="386" height="54" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1"/>')
    body.append(f'<text x="462" y="344" font-family="{SANS}" font-size="14" font-weight="700" fill="{RED}">Discrepancia detectada → Orientación y aclaración</text>')
    body.append(f'<text x="462" y="363" font-family="{SANS}" font-size="12.5" fill="{INK}">«Fiscalización no es igual a multar» (01:50) · Escucha y soporte.</text>')

    return svg_wrap(
        w, h,
        "Ecosistema conceptual de interoperabilidad: banca, SAREN y SENIAT",
        "Red conceptual que vincula sistema bancario, SAREN y otras instituciones con el contraste y la atención del SENIAT.",
        "\n".join(body),
        "Red de interoperabilidad · vínculos conceptuales no cuantitativos",
        "Interpretación académica ENAHP–IUT (01:50; Venezuela Renace, Enfoque 4) · No representa APIs ni integración técnica certificada."
    )


# 04 — Arquitectura conceptual de bases de datos
def fig04():
    w, h = 860, 442
    strata = [
        ("ESTRATO 1", "Fuentes de registro dispersas", NAVY, NAVY_SOFT,
         [("Declaraciones tributarias", "IVA, ISLR, facturas emitidas"),
          ("Movimientos financieros", "Puntos de venta, pago móvil, abonos"),
          ("Registros institucionales", "RIF, SAREN y datos de titularidad")]),
        ("ESTRATO 2", "Normalización y contraste analítico", TEAL, TEAL_SOFT,
         [("Identificación de titular", "Separa cuenta personal y jurídica"),
          ("Alineación de período", "Vincula fecha de cobro y devengo"),
          ("Clasificación económica", "Venta gravada vs préstamo o traspaso")]),
        ("ESTRATO 3", "Pregunta verificable y documentación", RED, RED_SOFT,
         [("Hipótesis acotada", "Precisa la diferencia observada"),
          ("Diálogo institucional", "Solicita explicación y soporte"),
          ("Registro de cierre", "Aclaración aceptada o rectificación")]),
    ]
    body = []
    y = 58
    for idx, (tag, title, col, bg, boxes) in enumerate(strata):
        body.append(f'<rect x="28" y="{y}" width="804" height="104" fill="{bg}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="28" y="{y}" width="174" height="104" fill="{col}"/>')
        body.append(f'<text x="42" y="{y+26}" font-family="{SANS}" font-size="11" font-weight="700" letter-spacing="1" fill="{YELLOW}">{tag}</text>')
        body.append(text_lines(42, y + 46, wrap_lines(title, 18), size=13.5, leading=17, fill=WHITE, weight="700"))
        for j, (bt, bd) in enumerate(boxes):
            bx = 216 + j * 202
            body.append(f'<rect x="{bx}" y="{y+16}" width="190" height="72" fill="{WHITE}" stroke="{LINE}" stroke-width="1"/>')
            body.append(f'<text x="{bx+12}" y="{y+38}" font-family="{SANS}" font-size="12.8" font-weight="700" fill="{INK}">{escape(bt)}</text>')
            body.append(text_lines(bx + 12, y + 57, wrap_lines(bd, 25), size=11.5, leading=15, fill=MUTED))
        if idx < 2:
            body.append(f'<line x1="514" y1="{y+104}" x2="514" y2="{y+118}" stroke="{col}" stroke-width="2" marker-end="url(#arr-muted)"/>')
        y += 120

    return svg_wrap(
        w, h,
        "Arquitectura conceptual de bases de datos y detección de discrepancias",
        "Tres estratos analíticos para pasar de registros dispersos a una pregunta verificable ante el contribuyente.",
        "\n".join(body),
        "Arquitectura de información · modelo analítico por estratos",
        "Elaboración académica ENAHP–IUT (01:50, 20:10, 20:39) · Modelo conceptual, no arquitectura de software en producción."
    )


# 05 — Reducción de barreras burocráticas
def fig05():
    w, h = 860, 422
    rows = [
        ("Renovación periódica del RIF", "Trámite recurrente por vencimiento del registro.",
         "Eliminación del vencimiento relatada (03:14).", "Reduce tiempo administrativo recurrente", NAVY),
        ("Máquinas fiscales obligatorias", "Desembolso fijo de equipo y homologaciones.",
         "Retiro de obligatoriedad y multa; uso opcional (03:14, 22:01).", "Reduce costo fijo de entrada en pymes", TEAL),
        ("Cartelera fiscal", "Exigencia formal física en el establecimiento.",
         "Eliminación anunciada (síntesis presidencial 16/08/2026).", "Menor fricción de cumplimiento inicial", RED),
        ("Costos de facturación", "Barrera operativa para pequeños comerciantes.",
         "Imprenta digital (expectativa -80 % costo) y SENIAT App gratis.", "Amplía alternativas sin fijar nueva alícuota", INK),
    ]
    body = [
        f'<text x="28" y="68" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{MUTED}">BARRERA PREVIA</text>',
        f'<text x="310" y="68" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{NAVY}">MEDIDA RELATADA O ANUNCIADA</text>',
        f'<text x="646" y="68" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{TEAL}">EFECTO ECONÓMICO ESPERADO</text>',
        f'<line x1="28" y1="78" x2="832" y2="78" stroke="{LINE}" stroke-width="1"/>',
    ]
    y = 88
    for barrera, desc, medida, efecto, col in rows:
        body.append(f'<rect x="28" y="{y}" width="256" height="66" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="28" y="{y}" width="4" height="66" fill="{RED}"/>')
        body.append(f'<text x="42" y="{y+24}" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">{escape(barrera)}</text>')
        body.append(text_lines(42, y + 42, wrap_lines(desc, 36), size=11.5, leading=15, fill=MUTED))
        body.append(f'<line x1="286" y1="{y+33}" x2="306" y2="{y+33}" stroke="{MUTED}" stroke-width="1.5" marker-end="url(#arr-muted)"/>')

        body.append(f'<rect x="310" y="{y}" width="312" height="66" fill="{NAVY_SOFT}" stroke="{LINE}" stroke-width="1"/>')
        body.append(text_lines(322, y + 26, wrap_lines(medida, 42), size=12.5, leading=17, fill=INK, weight="600"))
        body.append(f'<line x1="624" y1="{y+33}" x2="642" y2="{y+33}" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#arr-teal)"/>')

        body.append(f'<rect x="646" y="{y}" width="186" height="66" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1"/>')
        body.append(text_lines(656, y + 21, wrap_lines(efecto, 22), size=11.8, leading=15.5, fill=TEAL, weight="700"))
        y += 74

    return svg_wrap(
        w, h,
        "Reducción de barreras burocráticas y costos fijos de entrada",
        "Comparación de barreras administrativas previas frente a simplificaciones relatadas o anunciadas para facilitar la formalización.",
        "\n".join(body),
        "Simplificación administrativa · costos de cumplimiento",
        "Entrevista (03:14, 17:14, 22:01) y síntesis presidencial (16/08/2026) · Alcance normativo sujeto a verificación legal."
    )


# 06 — Ampliación de la base y relación con recaudación
def fig06():
    w, h = 860, 382
    steps = [
        ("01", "Menor barrera de entrada", "Trámites simplificados y opciones gratuitas de facturación.", NAVY, NAVY_SOFT),
        ("02", "Incorporación formal", "Nuevos registros de pequeños y medianos comerciantes.", TEAL, TEAL_SOFT),
        ("03", "Cumplimiento continuo", "Declaración regular y libros claros según actividad real.", TEAL, TEAL_SOFT),
        ("04", "Base más amplia", "Distribución más equitativa de la carga y sostenibilidad fiscal.", RED, RED_SOFT),
    ]
    body = []
    bw = 186
    gap = 20
    for i, (num, title, desc, col, bg) in enumerate(steps):
        x = 28 + i * (bw + gap)
        body.append(f'<rect x="{x}" y="68" width="{bw}" height="156" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
        body.append(f'<text x="{x+14}" y="98" font-family="{SERIF}" font-size="24" font-style="italic" fill="{col}">{num}</text>')
        body.append(text_lines(x + 14, 124, wrap_lines(title, 18), size=14.5, leading=18.5, fill=INK, weight="700"))
        body.append(text_lines(x + 14, 166, wrap_lines(desc, 23), size=12, leading=16, fill=MUTED))
        if i < 3:
            body.append(f'<line x1="{x+bw+2}" y1="146" x2="{x+bw+gap-3}" y2="146" stroke="{INK}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')

    # Control box underneath
    body.append(f'<rect x="28" y="244" width="804" height="86" fill="{YELLOW_SOFT}" stroke="{YELLOW}" stroke-width="1.5"/>')
    body.append(badge(44, 256, "Control científico ENAHP–IUT", WHITE, INK, 198))
    body.append(f'<text x="256" y="271" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">La relación no es automática ni mecánica</text>')
    body.append(text_lines(44, 296, ["Bajar alícuotas o trámites no garantiza por sí solo mayor recaudación: el resultado depende del", "crecimiento económico real, la continuidad en las declaraciones y la base imponible efectiva."], size=12.5, leading=17, fill=INK))

    return svg_wrap(
        w, h,
        "Ampliación de la base de contribuyentes y relación con la recaudación",
        "Secuencia analítica que distingue incorporación al registro, cumplimiento continuo y capacidad recaudatoria condicionada.",
        "\n".join(body),
        "Lógica fiscal · ampliación de base vs intensidad de carga",
        "Interpretación académica (entrevista 01:50, 03:14; Venezuela Renace párrs. 55 y 61) · Sin causalidad cuantificada."
    )


# 07 — Ecosistema de servicios digitales y SENIAT App
def fig07():
    w, h = 860, 405
    body = [
        # Left box: Alternative channels
        f'<rect x="28" y="64" width="224" height="220" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>',
        f'<rect x="28" y="64" width="224" height="5" fill="{MUTED}"/>',
        f'<text x="44" y="92" font-family="{SERIF}" font-size="17" font-weight="600" fill="{INK}">Opciones coexistentes</text>',
        f'<text x="44" y="112" font-family="{SANS}" font-size="12" fill="{MUTED}">Uso voluntario (07:17 y 22:01)</text>',
        f'<rect x="44" y="128" width="192" height="42" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="56" y="146" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Sistemas administrativos</text>',
        f'<text x="56" y="162" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Software propio o certificado</text>',
        f'<rect x="44" y="178" width="192" height="42" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="56" y="196" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Imprenta digital</text>',
        f'<text x="56" y="212" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Expectativa -80 % costo (17:14)</text>',
        f'<rect x="44" y="228" width="192" height="42" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="56" y="246" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Máquina fiscal</text>',
        f'<text x="56" y="262" font-family="{SANS}" font-size="11.5" fill="{MUTED}">No obligatoria; sigue permitida</text>',

        # Center hub: SENIAT App
        f'<rect x="284" y="64" width="320" height="220" fill="{NAVY_SOFT}" stroke="{NAVY}" stroke-width="2"/>',
        badge(300, 78, "Anuncio · Gratuita y opcional", NAVY, WHITE, 198),
        f'<text x="300" y="126" font-family="{SERIF}" font-size="24" font-weight="600" fill="{NAVY}">SENIAT App</text>',
        f'<text x="300" y="145" font-family="{SANS}" font-size="12.5" fill="{MUTED}">Prevista al aprobarse las leyes (07:17, 09:03)</text>',
        f'<rect x="300" y="160" width="138" height="50" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="310" y="180" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Facturación</text>',
        f'<text x="310" y="197" font-family="{SANS}" font-size="11.5" fill="{TEAL}">Con modo offline</text>',
        f'<rect x="450" y="160" width="138" height="50" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="460" y="180" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">RIF digital</text>',
        f'<text x="460" y="197" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Acceso integrado</text>',
        f'<rect x="300" y="220" width="138" height="50" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="310" y="240" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Información</text>',
        f'<text x="310" y="257" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Consulta tributaria</text>',
        f'<rect x="450" y="220" width="138" height="50" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="460" y="240" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{INK}">Movimientos</text>',
        f'<text x="460" y="257" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Transferencias / llave</text>',

        # Right box: Operational contingency
        f'<rect x="636" y="64" width="196" height="220" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.2"/>',
        f'<text x="650" y="92" font-family="{SERIF}" font-size="15.5" font-weight="600" fill="{TEAL}">Continuidad operativa</text>',
        f'<rect x="652" y="108" width="164" height="72" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="662" y="128" font-family="{SANS}" font-size="12" font-weight="700" fill="{TEAL}">Sin conectividad</text>',
        text_lines(662, 145, ["Emisión offline anunciada", "en teléfono o laptop."], size=11.5, leading=15, fill=INK),
        f'<rect x="652" y="192" width="164" height="76" fill="{RED_SOFT}" stroke="{RED}"/>',
        f'<text x="662" y="212" font-family="{SANS}" font-size="12" font-weight="700" fill="{RED}">Límite físico</text>',
        text_lines(662, 229, ["Fallas eléctricas largas", "sin batería persisten", "como cuello de botella."], size=11.5, leading=14.5, fill=INK),

        # Connectors
        f'<line x1="252" y1="174" x2="280" y2="174" stroke="{NAVY}" stroke-width="1.6" stroke-dasharray="4 3"/>',
        f'<line x1="604" y1="174" x2="632" y2="174" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arr-teal)"/>',

        # Bottom banner
        f'<rect x="28" y="302" width="804" height="54" fill="{PAPER}" stroke="{LINE}"/>',
        f'<text x="44" y="325" font-family="{SANS}" font-size="13" font-weight="700" fill="{INK}">Condiciones de adopción (lectura ENAHP–IUT):</text>',
        f'<text x="44" y="344" font-family="{SANS}" font-size="12.5" fill="{MUTED}">La gratuidad elimina el precio de licencia, pero la adopción efectiva depende de dispositivo, energía, alfabetización digital y soporte.</text>',
    ]
    return svg_wrap(
        w, h,
        "Ecosistema anunciado de servicios digitales y SENIAT App",
        "Relación conceptual entre SENIAT App gratuita y opcional, sistemas coexistentes y contingencia ante fallas eléctricas.",
        "\n".join(body),
        "Servicios digitales · ecosistema conceptual anunciado",
        "Interpretación académica (entrevista 07:17, 09:03; Venezuela Renace pol. 1.10 y 2.3) · No representa maqueta ni interfaz oficial."
    )


# 08 — Armonización tributaria territorial
def fig08():
    w, h = 860, 390
    levels = [
        ("NIVEL NACIONAL", "Ejecutivo / SENIAT", "Reforma anunciada (COT, IVA, ISLR) y simplificación de trámites.", NAVY, NAVY_SOFT),
        ("NIVEL ESTADAL", "Gobernaciones", "Mesa de concertación territorial mencionada en la entrevista (09:57).", TEAL, TEAL_SOFT),
        ("NIVEL MUNICIPAL", "Alcaldías", "Patentes, tasas y liquidaciones anuales consultadas por la audiencia (09:28).", RED, RED_SOFT),
    ]
    body = []
    y = 64
    for tag, actor, desc, col, bg in levels:
        body.append(f'<rect x="28" y="{y}" width="446" height="76" fill="{bg}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="28" y="{y}" width="6" height="76" fill="{col}"/>')
        body.append(badge(46, y + 12, tag, WHITE, col, 130))
        body.append(f'<text x="186" y="{y+27}" font-family="{SERIF}" font-size="18" font-weight="600" fill="{INK}">{escape(actor)}</text>')
        body.append(f'<text x="46" y="{y+55}" font-family="{SANS}" font-size="12.5" fill="{INK}">{escape(desc)}</text>')
        body.append(f'<path d="M474 {y+38} H524" stroke="{col}" stroke-width="1.8" marker-end="url(#arr-muted)"/>')
        y += 92

    # Convergence target: Contribuyente formal
    body.append(f'<rect x="530" y="64" width="302" height="260" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    body.append(f'<rect x="530" y="64" width="302" height="36" fill="{INK}"/>')
    body.append(f'<text x="681" y="87" font-family="{SANS}" font-size="12" font-weight="700" letter-spacing="1" fill="{WHITE}" text-anchor="middle">CONTRIBUYENTE FORMAL</text>')
    body.append(f'<text x="548" y="124" font-family="{SERIF}" font-size="17" font-weight="600" fill="{INK}">Variables de análisis</text>')
    items = [
        ("1. Autoridad competente", "Distinguir tributo nacional, estadal o municipal."),
        ("2. Base imponible", "No sumar tasas con bases económicas distintas."),
        ("3. Calendario", "Soportar vencimientos y liquidaciones múltiples."),
        ("4. Costo de gestión", "Tiempo y documentación por cada jurisdicción."),
    ]
    iy = 148
    for it, idesc in items:
        body.append(f'<text x="548" y="{iy}" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{NAVY}">{escape(it)}</text>')
        body.append(f'<text x="548" y="{iy+16}" font-family="{SANS}" font-size="11.5" fill="{MUTED}">{escape(idesc)}</text>')
        iy += 42

    return svg_wrap(
        w, h,
        "Armonización tributaria territorial y carga acumulada",
        "Convergencia de los niveles nacional, estadal y municipal sobre el contribuyente formal y criterios para evaluar cargas.",
        "\n".join(body),
        "Matriz territorial · coordinación multinivel anunciada",
        "Interpretación académica (09:28, 09:57; síntesis Fedecámaras 08/10/2026) · Sin tasas municipales estandarizadas en el corpus."
    )


# 09 — Carriles de atención institucional (Swimlane)
def fig09():
    w, h = 860, 410
    body = [
        # Lane headers
        f'<rect x="28" y="62" width="128" height="134" fill="{NAVY}"/>',
        f'<text x="92" y="122" font-family="{SERIF}" font-size="18" font-weight="600" fill="{WHITE}" text-anchor="middle">Fiscal asesor</text>',
        f'<text x="92" y="144" font-family="{SANS}" font-size="11.5" fill="{YELLOW}" text-anchor="middle">Desde el SENIAT</text>',

        f'<rect x="28" y="212" width="128" height="134" fill="{TEAL}"/>',
        f'<text x="92" y="272" font-family="{SERIF}" font-size="16" font-weight="600" fill="{WHITE}" text-anchor="middle">Contribuyente</text>',
        f'<text x="92" y="294" font-family="{SANS}" font-size="11.5" fill="{WHITE}" text-anchor="middle">Comercio / Pyme</text>',

        # Lane backgrounds
        f'<rect x="156" y="62" width="676" height="134" fill="{NAVY_SOFT}" stroke="{LINE}"/>',
        f'<rect x="156" y="212" width="676" height="134" fill="{TEAL_SOFT}" stroke="{LINE}"/>',
    ]

    # Step 1 (Fiscal)
    body.append(f'<rect x="172" y="80" width="146" height="98" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.2"/>')
    body.append(badge(180, 88, "01 · Contraste", NAVY_SOFT, NAVY, 96))
    body.append(text_lines(180, 126, ["Compara ventas", "declaradas frente a", "flujos registrados."], size=12, leading=16, fill=INK))

    # Step 2 (Fiscal -> Contribuyente)
    body.append(f'<rect x="338" y="80" width="146" height="98" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.2"/>')
    body.append(badge(346, 88, "02 · Contacto", NAVY_SOFT, NAVY, 94))
    body.append(text_lines(346, 126, ["Formula pregunta", "precisa sin presumir", "sanción automática."], size=12, leading=16, fill=INK))
    body.append(f'<line x1="318" y1="129" x2="334" y2="129" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')
    body.append(f'<path d="M411 178 V226" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arr-teal)"/>')

    # Step 3 (Contribuyente)
    body.append(f'<rect x="338" y="230" width="312" height="98" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.2"/>')
    body.append(badge(348, 238, "03 · Aclaración y soporte", TEAL_SOFT, TEAL, 176))
    body.append(text_lines(348, 276, [
        "Aporta contexto económico (traspaso, préstamo o venta)",
        "o reconoce error y presenta acta sustitutiva (20:39)."
    ], size=12.2, leading=17, fill=INK))
    body.append(f'<path d="M580 230 V182" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')

    # Step 4 (Fiscal)
    body.append(f'<rect x="504" y="80" width="150" height="98" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.2"/>')
    body.append(badge(512, 88, "04 · Orientación", NAVY_SOFT, NAVY, 108))
    body.append(text_lines(512, 126, ["Valora evidencia,", "orienta y documenta", "la aclaración."], size=12, leading=16, fill=INK))
    body.append(f'<line x1="654" y1="129" x2="670" y2="129" stroke="{RED}" stroke-width="1.8" marker-end="url(#arr-red)"/>')

    # Step 5 (Cierre)
    body.append(f'<rect x="674" y="80" width="142" height="98" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1.2"/>')
    body.append(badge(682, 88, "05 · Resolución", WHITE, RED, 104))
    body.append(text_lines(682, 126, ["Cierre aclarado,", "rectificación o", "última opción: multa."], size=12, leading=16, fill=INK))

    return svg_wrap(
        w, h,
        "Nueva dinámica de atención institucional: cruce, diálogo y documentación",
        "Diagrama de carriles entre el fiscal asesor y el contribuyente desde el contraste de datos hasta la aclaración documentada.",
        "\n".join(body),
        "Carriles de proceso (swimlane) · atención institucional",
        "Síntesis académica ENAHP–IUT (01:50, 13:32, 20:10–20:52) · No describe un procedimiento administrativo reglamentado."
    )


# 10 — Transformación: Fiscal de campo vs Fiscal asesor
def fig10():
    w, h = 860, 472
    dims = [
        ("Lugar principal", "Actuación presencial en establecimientos comerciales.", "Atención institucional y análisis desde el SENIAT."),
        ("Insumo inicial", "Inspección directa en sitio y revisión física.", "Cruce de flujos financieros, registros y declaraciones."),
        ("Enfoque de trato", "Control presencial percibido como punitivo.", "Orientación, asesoría y acompañamiento al contribuyente."),
        ("Ante discrepancias", "Levantamiento en visita de campo.", "Pregunta focalizada, escucha, soporte y acta sustitutiva."),
        ("Competencia clave", "Auditoría presencial y verificación física.", "Análisis de datos, criterio tributario y comunicación clara."),
    ]
    body = [
        f'<rect x="28" y="60" width="150" height="44" fill="{PAPER}" stroke="{LINE}"/>',
        f'<text x="40" y="87" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{MUTED}">DIMENSIÓN</text>',

        f'<rect x="178" y="60" width="322" height="44" fill="{NAVY}"/>',
        f'<text x="194" y="80" font-family="{SERIF}" font-size="17" font-weight="600" fill="{WHITE}">Fiscal tributario de campo</text>',
        f'<text x="194" y="96" font-family="{SANS}" font-size="11" fill="{YELLOW}">Concepción inicial del PNF (hace ~3 meses)</text>',

        f'<rect x="510" y="60" width="322" height="44" fill="{TEAL}"/>',
        f'<text x="526" y="80" font-family="{SERIF}" font-size="17" font-weight="600" fill="{WHITE}">Fiscal asesor desde el SENIAT</text>',
        f'<text x="526" y="96" font-family="{SANS}" font-size="11" fill="{WHITE}">Nueva orientación anunciada (02/12/2026)</text>',
    ]
    y = 104
    for i, (dim, left, right) in enumerate(dims):
        bg = WHITE if i % 2 == 0 else PAPER
        body.append(f'<rect x="28" y="{y}" width="150" height="52" fill="{bg}" stroke="{LINE}"/>')
        body.append(f'<text x="40" y="{y+30}" font-family="{SANS}" font-size="13" font-weight="700" fill="{INK}">{escape(dim)}</text>')

        body.append(f'<rect x="178" y="{y}" width="322" height="52" fill="{bg}" stroke="{LINE}"/>')
        body.append(text_lines(192, y + 23, wrap_lines(left, 41), size=12.5, leading=16.5, fill=MUTED))

        body.append(f'<rect x="510" y="{y}" width="322" height="52" fill="{TEAL_SOFT if i % 2 == 0 else WHITE}" stroke="{LINE}"/>')
        body.append(text_lines(524, y + 23, wrap_lines(right, 41), size=12.5, leading=16.5, fill=INK, weight="600"))
        y += 52

    # Legal safeguard footer box
    body.append(f'<rect x="28" y="{y+12}" width="804" height="42" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1"/>')
    body.append(f'<text x="44" y="{y+37}" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{RED}">Precisión jurídica: </text>')
    body.append(f'<text x="158" y="{y+37}" font-family="{SANS}" font-size="12.5" fill="{INK}">El giro anunciado hacia asesoría y análisis digital no deroga las facultades legales de fiscalización.</text>')

    return svg_wrap(
        w, h,
        "Transformación del paradigma: del fiscal de campo al fiscal asesor",
        "Comparación en cinco dimensiones entre el enfoque inicial del PNF y la orientación de fiscal asesor anunciada por el SENIAT.",
        "\n".join(body),
        "Núcleo institucional · cambio de paradigma profesional",
        "Entrevista (13:32, 20:52) y planteamiento del Dr. Félix Naranjo Flores (ENAHP–IUT) · Contraste de énfasis de gestión."
    )


# 11 — Digitalización aduanera (90% / 10%)
def fig11():
    w, h = 860, 370
    # Proportional bar width = 804px (90% = 723.6, 10% = 80.4)
    body = [
        f'<text x="28" y="72" font-family="{SERIF}" font-size="20" font-weight="600" fill="{INK}">Distribución documental anunciada para el nuevo portal aduanero (1T 2027)</text>',
        f'<rect x="28" y="92" width="724" height="62" fill="{NAVY}"/>',
        f'<text x="48" y="122" font-family="{SERIF}" font-size="28" font-weight="600" fill="{WHITE}">90 %</text>',
        f'<text x="130" y="117" font-family="{SANS}" font-size="14" font-weight="700" fill="{WHITE}">Documentación completamente digital</text>',
        f'<text x="130" y="136" font-family="{SANS}" font-size="12" fill="{YELLOW}">Tramitación previa en portal · elimina requisitos redundantes ya registrados</text>',

        f'<rect x="752" y="92" width="80" height="62" fill="{YELLOW}"/>',
        f'<text x="792" y="120" font-family="{SERIF}" font-size="22" font-weight="600" fill="{INK}" text-anchor="middle">10 %</text>',
        f'<text x="792" y="138" font-family="{SANS}" font-size="11" font-weight="700" fill="{INK}" text-anchor="middle">Físico</text>',

        # Two comparison cards underneath
        f'<rect x="28" y="178" width="390" height="142" fill="{PAPER}" stroke="{LINE}"/>',
        f'<rect x="28" y="178" width="390" height="5" fill="{RED}"/>',
        f'<text x="44" y="206" font-family="{SERIF}" font-size="17.5" font-weight="600" fill="{RED}">Fricción relatada («carretillas de papel»)</text>',
        text_lines(44, 232, [
            "• Entrega física voluminosa por cada contenedor importado.",
            "• Exigencia de documentos ya existentes en el SENIAT",
            "  (como RIF y comprobante de pago del ISLR).",
            "• Barrera desproporcionada para pequeños importadores."
        ], size=12.5, leading=19.5, fill=INK),

        f'<rect x="442" y="178" width="390" height="142" fill="{TEAL_SOFT}" stroke="{TEAL}"/>',
        f'<rect x="442" y="178" width="390" height="5" fill="{TEAL}"/>',
        f'<text x="458" y="206" font-family="{SERIF}" font-size="17.5" font-weight="600" fill="{TEAL}">Alcance y límite de la meta (18:18)</text>',
        text_lines(458, 232, [
            "• El 90 % mide proporción del soporte documental previsto.",
            "• El 10 % restante corresponde al retiro físico de la carga.",
            "• No constituye tasa de despliegue ya alcanzada ni",
            "  medición certificada de tiempos de despacho portuario."
        ], size=12.5, leading=19.5, fill=INK),
    ]
    return svg_wrap(
        w, h,
        "Digitalización aduanera anunciada: meta 90 % digital y 10 % físico",
        "Distribución documental anunciada para el primer trimestre de 2027 en trámites aduaneros.",
        "\n".join(body),
        "Aduanas · meta documental anunciada (entrevista 18:18)",
        "Meta anunciada para 1T 2027 · La facturación interna (imprenta digital / SENIAT App) se analiza en bloque separado."
    )


# 12 — Gestión de discrepancias y libros claros (OBS-08 remediada)
def fig12():
    w, h = 860, 456
    body = [
        # Left inputs (widened & wrapped cleanly with >= 14px padding)
        f'<rect x="28" y="66" width="224" height="82" fill="{NAVY_SOFT}" stroke="{NAVY}" stroke-width="1.3"/>',
        f'<text x="42" y="92" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{NAVY}">Ventas declaradas</text>',
        text_lines(42, 112, ["«Libros claros»: declarar", "las ventas reales efectuadas."], size=11.8, leading=16, fill=INK),

        f'<rect x="28" y="168" width="224" height="82" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.3"/>',
        f'<text x="42" y="194" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{TEAL}">Flujos financieros</text>',
        text_lines(42, 214, ["Puntos de venta, pago móvil", "y movimientos bancarios."], size=11.8, leading=16, fill=INK),

        # Converge to central analytical decision node
        f'<path d="M252 107 H272 V158 H286" fill="none" stroke="{NAVY}" stroke-width="1.6"/>',
        f'<path d="M252 209 H272 V158 H286" fill="none" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#arr-navy)"/>',

        f'<rect x="290" y="110" width="176" height="96" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>',
        badge(304, 122, "Contraste", YELLOW_SOFT, INK, 84),
        f'<text x="304" y="160" font-family="{SERIF}" font-size="16.5" font-weight="600" fill="{INK}">¿Existe diferencia?</text>',
        text_lines(304, 179, ["Clasificar origen, titular", "y período económico."], size=11.5, leading=15, fill=MUTED),

        # 3 branches right (analytical scenarios — NOT automatic administrative resolutions)
        f'<path d="M466 136 H490 V94 H504" fill="none" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#arr-teal)"/>',
        f'<path d="M466 158 H504" fill="none" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr-navy)"/>',
        f'<path d="M466 180 H490 V260 H504" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#arr-red)"/>',

        # Scenario A
        f'<rect x="508" y="62" width="324" height="72" fill="{TEAL_SOFT}" stroke="{TEAL}"/>',
        f'<text x="522" y="84" font-family="{SANS}" font-size="12.6" font-weight="700" fill="{TEAL}">A. Movimiento no gravable (hipótesis aclarada)</text>',
        text_lines(522, 102, ["Préstamo, traspaso propio o reintegro soportado;", "cierre analítico sin presumir infracción."], size=11.4, leading=15, fill=INK),

        # Scenario B
        f'<rect x="508" y="144" width="324" height="72" fill="{NAVY_SOFT}" stroke="{NAVY}"/>',
        f'<text x="522" y="166" font-family="{SANS}" font-size="12.6" font-weight="700" fill="{NAVY}">B. Error de declaración (orientación declarada)</text>',
        text_lines(522, 184, ["Aclaración ante el SENIAT y posible acta sustitutiva", "(20:39), conforme al procedimiento aplicable."], size=11.4, leading=15, fill=INK),

        # Scenario C
        f'<rect x="508" y="226" width="324" height="72" fill="{RED_SOFT}" stroke="{RED}"/>',
        f'<text x="522" y="248" font-family="{SANS}" font-size="12.6" font-weight="700" fill="{RED}">C. Diferencia no subsanada (última instancia)</text>',
        text_lines(522, 266, ["«La última opción será la multa» (20:52), sujeta", "a garantías y procedimientos del marco legal."], size=11.4, leading=15, fill=INK),

        # Bottom note — OBS-08 exact phrasing & 2-line clean wrap
        f'<rect x="28" y="318" width="804" height="82" fill="{PAPER}" stroke="{LINE}"/>',
        f'<text x="44" y="341" font-family="{SANS}" font-size="12.8" font-weight="700" fill="{INK}">Orientación metodológica para el PNF:</text>',
        text_lines(44, 362, [
            "Separar cuentas personales y jurídicas (13:32) y clasificar cada abono según su soporte evita confundir movimientos",
            "bancarios con ventas omitidas. Las salidas del árbol representan escenarios analíticos, no resoluciones automáticas."
        ], size=11.8, leading=17, fill=MUTED),
    ]
    return svg_wrap(
        w, h,
        "Gestión de discrepancias y alcance de libros claros",
        "Árbol analítico desde el contraste entre ventas declaradas y flujos financieros hacia escenarios de aclaración, posible rectificación o última instancia legal.",
        "\n".join(body),
        "Árbol analítico · «libros claros» y gestión de discrepancias (20:10–20:52)",
        "Interpretación académica ENAHP–IUT · Escenarios de orientación analítica, no resoluciones administrativas automáticas."
    )


# 13 — Comercio exterior, aranceles y facturación
def fig13():
    w, h = 860, 415
    quads = [
        (28, 62, "1. Valor comercial de bienes", "Balanza de pagos · Tabla 30 (p. 95)", NAVY, NAVY_SOFT,
         ["Mide valor monetario en miles de millones USD",
          "de exportaciones e importaciones (totales y no",
          "hidrocarburíferas). No mide volumen físico ni",
          "equivale a recaudación tributaria del SENIAT."]),
        (444, 62, "2. Revisión arancelaria en estudio", "Entrevista 22:01 · Finanzas y COMEX", TEAL, TEAL_SOFT,
         ["Evaluación conjunta anunciada sin rebajas",
          "cuantificadas. Su análisis económico requiere",
          "separar insumos productivos, bienes de capital",
          "y bienes finales (como vehículos)."]),
        (28, 224, "3. Ingresos fiscales por aranceles", "Sector público · Tablas 28 y 29 (pp. 93–94)", RED, RED_SOFT,
         ["Partida del Gobierno central: 2,1 % PIB (2025 E)",
          "a 3,6 % PIB (2036 P); 2,1 a 10,5 USD MMM eq.",
          "Depende de base imponible, valor importado",
          "y eficiencia aduanera, no solo de la alícuota."]),
        (444, 224, "4. Facturación y máquinas fiscales", "Tema diferenciado · Entrevista 22:01", INK, PAPER,
         ["Operación tributaria interna distinta al comercio",
          "exterior. Las máquinas fiscales no están",
          "suspendidas: se elimina la obligatoriedad y",
          "coexisten con imprenta digital y SENIAT App."]),
    ]
    body = []
    for x, y, title, sub, col, bg, lines in quads:
        body.append(f'<rect x="{x}" y="{y}" width="388" height="144" fill="{bg}" stroke="{LINE}" stroke-width="1"/>')
        body.append(f'<rect x="{x}" y="{y}" width="388" height="5" fill="{col}"/>')
        body.append(f'<text x="{x+16}" y="{y+30}" font-family="{SERIF}" font-size="18" font-weight="600" fill="{col}">{escape(title)}</text>')
        body.append(f'<text x="{x+16}" y="{y+49}" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{MUTED}">{escape(sub)}</text>')
        body.append(text_lines(x + 16, y + 74, lines, size=12.5, leading=17, fill=INK))

    return svg_wrap(
        w, h,
        "Relaciones diferenciadas entre comercio exterior, aranceles y facturación",
        "Matriz que separa valor comercial, revisión arancelaria, ingresos fiscales por aranceles y facturación interna.",
        "\n".join(body),
        "Comercio exterior y aduanas · cuatro dimensiones separadas",
        "Elaboración académica ENAHP–IUT (entrevista 21:13–23:23; Venezuela Renace tablas 28–30) · Sin mezclar unidades ni ámbitos."
    )


# 14 — Matriz de 9 competencias del fiscal asesor (alineada con OBS-09)
def fig14():
    w, h = 860, 445
    domains = [
        ("DOMINIO I", "Análisis fiscal y de datos", NAVY, NAVY_SOFT,
         [("1. Alfabetización y análisis de datos", "Lectura de series, cruces y anomalías."),
          ("2. Competencias tributarias", "Dominio de COT, IVA, ISLR y aduanas."),
          ("3. Gestión de información", "Trazabilidad de fuentes, fechas y soportes.")],
         "Eje estratégico PNF: profundizar el análisis de información financiera, tributaria e interoperabilidad."),
        ("DOMINIO II", "Atención y criterio profesional", TEAL, TEAL_SOFT,
         [("4. Atención institucional", "Orientación y acompañamiento técnico."),
          ("5. Comunicación efectiva", "Explicación clara al contribuyente."),
          ("6. Criterio profesional", "Valorar contexto económico y jurídico.")],
         "Eje estratégico PNF: fortalecer la gestión de discrepancias y el asesoramiento institucional."),
        ("DOMINIO III", "Gobernanza, ética y evolución", RED, RED_SOFT,
         [("7. Actualización normativa", "Seguimiento de reformas y providencias."),
          ("8. Ética y confidencialidad", "Resguardo de datos bancarios y reserva fiscal."),
          ("9. Formación permanente", "Adaptación a cambios tecnológicos y aduaneros.")],
         "Eje estratégico PNF: sostener el rigor jurídico, la confidencialidad de datos y la actualización continua."),
    ]
    body = []
    y = 60
    for tag, dtitle, col, bg, comps, ev in domains:
        body.append(f'<rect x="28" y="{y}" width="804" height="106" fill="{bg}" stroke="{LINE}"/>')
        body.append(f'<rect x="28" y="{y}" width="6" height="106" fill="{col}"/>')
        body.append(badge(46, y + 10, tag, WHITE, col, 96))
        body.append(f'<text x="152" y="{y+25}" font-family="{SERIF}" font-size="17" font-weight="600" fill="{INK}">{escape(dtitle)}</text>')
        for j, (ct, cd) in enumerate(comps):
            cx = 46 + j * 258
            body.append(f'<rect x="{cx}" y="{y+36}" width="246" height="44" fill="{WHITE}" stroke="{LINE}"/>')
            body.append(f'<text x="{cx+10}" y="{y+53}" font-family="{SANS}" font-size="12" font-weight="700" fill="{col}">{escape(ct)}</text>')
            body.append(f'<text x="{cx+10}" y="{y+70}" font-family="{SANS}" font-size="11.2" fill="{MUTED}">{escape(cd)}</text>')
        body.append(f'<text x="46" y="{y+97}" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{INK}">{escape(ev)}</text>')
        y += 118

    return svg_wrap(
        w, h,
        "Matriz de nueve competencias del nuevo perfil del fiscal asesor",
        "Tres dominios y nueve competencias profesionales propuestas por la ENAHP–IUT para el Programa Nacional de Formación.",
        "\n".join(body),
        "Perfil profesional · matriz de 9 competencias PNF",
        "Recomendación académica de la ENAHP–IUT · Amplía el perfil fiscal sin sustituir el fundamento jurídico."
    )


# 15 — Ruta de fortalecimiento del PNF (alineada con OBS-09 y sin desborde)
def fig15():
    w, h = 860, 365
    phases = [
        ("FASE 01", "Revisión del perfil", NAVY, NAVY_SOFT,
         ["Contrastación del diseño", "inicial de campo (PNF)", "con la orientación de", "asesoría y análisis digital."]),
        ("FASE 02", "Análisis y datos", TEAL, TEAL_SOFT,
         ["Profundización en", "información tributaria,", "flujos financieros e", "interoperabilidad de datos."]),
        ("FASE 03", "Criterio y asesoría", RED, RED_SOFT,
         ["Fortalecimiento del", "criterio jurídico, gestión", "de discrepancias y", "atención al contribuyente."]),
        ("FASE 04", "Mejora continua", INK, PAPER,
         ["Adecuación progresiva", "del PNF ante reformas", "(COT, IVA, ISLR) y", "nuevas plataformas."]),
    ]
    body = []
    pw = 186
    gap = 20
    for i, (tag, title, col, bg, lines) in enumerate(phases):
        x = 28 + i * (pw + gap)
        body.append(f'<rect x="{x}" y="68" width="{pw}" height="186" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        body.append(f'<rect x="{x}" y="68" width="{pw}" height="28" fill="{col}"/>')
        body.append(f'<text x="{x+pw/2}" y="86" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="1" fill="{WHITE}" text-anchor="middle">{tag}</text>')
        body.append(f'<text x="{x+14}" y="122" font-family="{SERIF}" font-size="15.5" font-weight="600" fill="{INK}">{escape(title)}</text>')
        body.append(text_lines(x + 14, 148, lines, size=12.2, leading=18, fill=MUTED))
        if i < 3:
            body.append(f'<line x1="{x+pw+2}" y1="160" x2="{x+pw+gap-3}" y2="160" stroke="{INK}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')

    # Feedback return arrow at bottom
    body.append(f'<path d="M740 254 V288 H121 V260" fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arr-teal)"/>')
    body.append(f'<rect x="260" y="274" width="340" height="26" fill="{WHITE}" stroke="{TEAL}"/>')
    body.append(f'<text x="430" y="291" font-family="{SANS}" font-size="12" font-weight="700" fill="{TEAL}" text-anchor="middle">Ciclo continuo de mejora curricular (ENAHP–IUT)</text>')

    return svg_wrap(
        w, h,
        "Ruta propuesta de fortalecimiento del Programa Nacional de Formación",
        "Secuencia pedagógica en cuatro fases con retroalimentación continua para actualizar el PNF.",
        "\n".join(body),
        "Respuesta académica · hoja de ruta del PNF",
        "Recomendación académica de los autores (Dr. Félix Naranjo Flores y Martin Morfe .°.) · No constituye norma oficial del SENIAT."
    )


# 16 — Instrumentos legales de la reforma anunciada
def fig16():
    w, h = 860, 395
    body = [
        # Column 1: Consultas sectoriales
        f'<rect x="28" y="62" width="236" height="270" fill="{PAPER}" stroke="{LINE}"/>',
        f'<rect x="28" y="62" width="236" height="5" fill="{TEAL}"/>',
        f'<text x="44" y="90" font-family="{SERIF}" font-size="17.5" font-weight="600" fill="{TEAL}">Mesas de consulta</text>',
        f'<text x="44" y="109" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Relatadas en 04:42 y 08/10/2026</text>',
        text_lines(44, 138, [
            "• Fedecámaras",
            "• Consecomercio",
            "• Escuela de Derecho",
            "• Escuela de Contadores",
            "• Cámaras agroindustriales",
            "• Cámaras farmacéuticas",
            "• Otros sectores productivos"
        ], size=12.8, leading=24, fill=INK),

        # Arrow 1->2
        f'<line x1="266" y1="196" x2="294" y2="196" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr-navy)"/>',

        # Column 2: 3 instrumentos en revisión
        f'<rect x="298" y="62" width="280" height="270" fill="{NAVY_SOFT}" stroke="{NAVY}" stroke-width="1.5"/>',
        badge(314, 76, "En discusión · sin alícuotas", NAVY, WHITE, 194),
        f'<text x="314" y="120" font-family="{SERIF}" font-size="16.8" font-weight="600" fill="{NAVY}">Tres instrumentos en revisión</text>',

        f'<rect x="314" y="136" width="248" height="52" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="326" y="156" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">Código Orgánico Tributario</text>',
        f'<text x="326" y="175" font-family="{SANS}" font-size="11.8" fill="{MUTED}">Enfoque no punitivo y actualización UT (12:54)</text>',

        f'<rect x="314" y="198" width="248" height="52" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="326" y="218" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">Ley del IVA</text>',
        f'<text x="326" y="237" font-family="{SANS}" font-size="11.8" fill="{MUTED}">No se aumenta; rebaja en evaluación (04:42)</text>',

        f'<rect x="314" y="260" width="248" height="52" fill="{WHITE}" stroke="{LINE}"/>',
        f'<text x="326" y="280" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{INK}">Ley del ISLR</text>',
        f'<text x="326" y="299" font-family="{SANS}" font-size="11.8" fill="{MUTED}">Revisión de cargas para 2027 sin tasa fijada</text>',

        # Column 3: Delimitación
        f'<rect x="602" y="62" width="230" height="270" fill="{RED_SOFT}" stroke="{RED}" stroke-width="1.2"/>',
        f'<text x="618" y="90" font-family="{SERIF}" font-size="17.5" font-weight="600" fill="{RED}">Frontera documental</text>',
        f'<text x="618" y="110" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{MUTED}">Consultado sin medida anunciada</text>',
        f'<rect x="618" y="126" width="198" height="78" fill="{WHITE}" stroke="{LINE}"/>',
        text_lines(628, 146, [
            "IGTF y contribución sobre",
            "pensiones: consultados en",
            "04:16 sin anuncio concreto",
            "de modificación en 04:42."
        ], size=11.8, leading=16, fill=INK),
        f'<rect x="618" y="216" width="198" height="96" fill="{YELLOW_SOFT}" stroke="{YELLOW}"/>',
        f'<text x="628" y="236" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{INK}">Estatus jurídico</text>',
        text_lines(628, 254, [
            "Son proyectos en discusión,",
            "no normas promulgadas ni",
            "vigentes al 06/12/2026."
        ], size=11.8, leading=16, fill=INK),
    ]
    return svg_wrap(
        w, h,
        "Instrumentos legales en revisión anunciada y mesas de consulta sectorial",
        "Relación entre consultas sectoriales, los tres instrumentos en revisión (COT, IVA, ISLR) y los límites de lo anunciado.",
        "\n".join(body),
        "Marco normativo anunciado · reforma fiscal 2027",
        "Entrevista (04:16, 04:42, 23:23) y Plan Venezuela Renace (pol. 2.2) · No implica vigencia legal ni nuevas alícuotas."
    )


# 17 — Realidad monetaria, inflación y Unidad Tributaria
def fig17():
    w, h = 860, 395
    cards = [
        ("VARIABLE 1", "Inflación (IPC fin de período)", NAVY, NAVY_SOFT,
         "Qué mide:", "Variación porcentual del nivel de precios entre cierres anuales.",
         "Evidencia en el corpus:", "Serie verificada en Tabla 27 (p. 92): 475 % (2025 E) → 72 % (2027 P) → 24 % (2031–2036 P).",
         "Estatus: Dato oficial del Plan"),
        ("VARIABLE 2", "Brecha cambiaria y cobros en euros", RED, RED_SOFT,
         "Qué mide:", "Diferencial entre referencias cambiarias en un mismo momento.",
         "Evidencia en el corpus:", "Planteada por audiencia (11:21); mención ambigua de 3,7 % en 11:54 sin frecuencia ni serie.",
         "Estatus: Sin serie comparable"),
        ("VARIABLE 3", "Unidad Tributaria (UT)", TEAL, TEAL_SOFT,
         "Qué mide:", "Escala legal de cuenta para obligaciones y sanciones tributarias.",
         "Evidencia en el corpus:", "Actualización anunciada en nuevo COT (12:54) sin valor, fórmula ni calendario publicado.",
         "Estatus: Reforma anunciada"),
    ]
    body = []
    cw = 256
    gap = 18
    for i, (tag, title, col, bg, l1, t1, l2, t2, st) in enumerate(cards):
        x = 28 + i * (cw + gap)
        body.append(f'<rect x="{x}" y="62" width="{cw}" height="278" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
        body.append(badge(x + 14, 76, tag, WHITE, col, 96))
        body.append(text_lines(x + 14, 118, wrap_lines(title, 21), size=17, leading=21, fill=INK, family=SERIF, weight="600"))
        body.append(f'<text x="{x+14}" y="164" font-family="{SANS}" font-size="11" font-weight="700" fill="{MUTED}">{escape(l1.upper())}</text>')
        body.append(text_lines(x + 14, 181, wrap_lines(t1, 31), size=12, leading=16, fill=INK))
        body.append(f'<text x="{x+14}" y="232" font-family="{SANS}" font-size="11" font-weight="700" fill="{MUTED}">{escape(l2.upper())}</text>')
        body.append(text_lines(x + 14, 249, wrap_lines(t2, 32), size=11.8, leading=15.5, fill=INK))
        body.append(f'<rect x="{x+14}" y="304" width="{cw-28}" height="24" fill="{WHITE}" stroke="{LINE}"/>')
        body.append(f'<text x="{x+cw/2}" y="320" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{escape(st)}</text>')

    return svg_wrap(
        w, h,
        "Inflación, brecha cambiaria y actualización de la Unidad Tributaria",
        "Separación metodológica de tres fenómenos monetarios abordados en el capítulo 06 y su nivel de evidencia documental.",
        "\n".join(body),
        "Realidad monetaria · tres variables, tres mediciones",
        "Elaboración académica ENAHP–IUT (11:21–12:54; Venezuela Renace tabla 27, párr. 79) · No infiere futuro valor de la UT."
    )


# 18 — Circuito fiscal: Cultura de pago y Tesoro Nacional
def fig18():
    w, h = 860, 378
    nodes = [
        ("01", "Confianza y menos trabas", "Bajar cargas y orientar al contribuyente (15:43).", NAVY, NAVY_SOFT),
        ("02", "Cultura de pago", "«Pagar lo justo» · analogía del condominio.", TEAL, TEAL_SOFT),
        ("03", "Tesoro Nacional", "Cuenta receptora de ingresos recaudados.", NAVY, NAVY_SOFT),
        ("04", "Gasto público", "Escuelas, servicios, vialidad y reconstrucción.", RED, RED_SOFT),
    ]
    body = []
    nw = 186
    gap = 20
    for i, (num, title, desc, col, bg) in enumerate(nodes):
        x = 28 + i * (nw + gap)
        body.append(f'<rect x="{x}" y="70" width="{nw}" height="150" fill="{bg}" stroke="{col}" stroke-width="1.3"/>')
        body.append(f'<text x="{x+14}" y="100" font-family="{SERIF}" font-size="23" font-style="italic" fill="{col}">{num}</text>')
        body.append(text_lines(x + 14, 126, wrap_lines(title, 18), size=14.5, leading=18.5, fill=INK, weight="700"))
        body.append(text_lines(x + 14, 168, wrap_lines(desc, 24), size=12, leading=16, fill=MUTED))
        if i < 3:
            body.append(f'<line x1="{x+nw+2}" y1="145" x2="{x+nw+gap-3}" y2="145" stroke="{INK}" stroke-width="1.8" marker-end="url(#arr-navy)"/>')

    body.append(f'<rect x="28" y="240" width="804" height="84" fill="{PAPER}" stroke="{LINE}"/>')
    body.append(badge(44, 252, "Límite de trazabilidad", RED_SOFT, RED, 152))
    body.append(f'<text x="208" y="267" font-family="{SANS}" font-size="13" font-weight="700" fill="{INK}">Distinción entre relación discursiva y ejecución presupuestaria</text>')
    body.append(text_lines(44, 291, ["La entrevista expone el destino general en el Tesoro (incluido Venezuela Renace y reconstrucción", "sísmica). Verificar el destino específico de cada bolívar exige registros de ejecución presupuestaria."], size=12.2, leading=16.5, fill=MUTED))

    return svg_wrap(
        w, h,
        "Cultura de pago, Tesoro Nacional y financiamiento de bienes públicos",
        "Circuito conceptual expuesto por el superintendente sobre confianza tributaria, ingreso al Tesoro y gasto público.",
        "\n".join(body),
        "Circuito fiscal · cultura de pago y destino de recursos (15:04–15:43)",
        "Interpretación académica ENAHP–IUT · La asignación de recursos corresponde a las autoridades presupuestarias competentes."
    )


# 19 — Condiciones de inversión y previsibilidad institucional
def fig19():
    w, h = 860, 412
    pillars = [
        ("Reglas tributarias claras", "Normas estables y publicadas sin incertidumbre interpretativa.", NAVY),
        ("Simplicidad de cumplimiento", "Trámites digitales, menos barreras y costos previsibles.", TEAL),
        ("Criterio uniforme", "Respuestas consistentes entre oficinas y funcionarios.", NAVY),
        ("Aclaración fundada", "Resolución oportuna y documentada de discrepancias.", RED),
    ]
    body = [
        # Top macro frame
        f'<rect x="28" y="60" width="804" height="64" fill="{NAVY_SOFT}" stroke="{NAVY}" stroke-width="1.4"/>',
        badge(44, 72, "Horizonte 2026–2036", NAVY, WHITE, 148),
        f'<text x="204" y="88" font-family="{SERIF}" font-size="19" font-weight="600" fill="{NAVY}">Plan Venezuela Renace · Estabilización y recuperación</text>',
        f'<text x="44" y="112" font-family="{SANS}" font-size="12.5" fill="{INK}">Marco macroeconómico invocado en el mensaje final al inversionista (24:35; párrs. 78–81, tablas 27 y 30).</text>',

        # 4 pillars
    ]
    pw = 189
    gap = 16
    for i, (pt, pd, col) in enumerate(pillars):
        x = 28 + i * (pw + gap)
        cx = x + pw / 2
        body.append(f'<line x1="{cx}" y1="124" x2="{cx}" y2="150" stroke="{col}" stroke-width="1.6" marker-end="url(#arr-muted)"/>')
        body.append(f'<rect x="{x}" y="154" width="{pw}" height="122" fill="{PAPER}" stroke="{LINE}"/>')
        body.append(f'<rect x="{x}" y="154" width="{pw}" height="4" fill="{col}"/>')
        body.append(text_lines(x + 12, 179, wrap_lines(pt, 19), size=13.5, leading=17, fill=INK, weight="700"))
        body.append(text_lines(x + 12, 217, wrap_lines(pd, 24), size=11.6, leading=15.5, fill=MUTED))
        body.append(f'<line x1="{cx}" y1="276" x2="{cx}" y2="302" stroke="{col}" stroke-width="1.6" marker-end="url(#arr-muted)"/>')

    # Bottom outcome bar
    body.append(f'<rect x="28" y="306" width="804" height="60" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.4"/>')
    body.append(f'<text x="44" y="330" font-family="{SERIF}" font-size="17.5" font-weight="600" fill="{TEAL}">Decisión del inversionista local y extranjero (evaluación observable)</text>')
    body.append(f'<text x="44" y="351" font-family="{SANS}" font-size="12.5" fill="{INK}">El mensaje de confianza abre expectativas, pero la inversión depende de seguridad jurídica, desempeño institucional y variables macroeconómicas.</text>')

    return svg_wrap(
        w, h,
        "Previsibilidad tributaria, clima de inversión y horizonte Venezuela Renace",
        "Mapa conceptual que conecta el marco de Venezuela Renace con cuatro pilares de previsibilidad administrativa para la inversión.",
        "\n".join(body),
        "Clima de inversión · condiciones institucionales observables",
        "Interpretación académica ENAHP–IUT (23:59–24:35; Venezuela Renace párrs. 78–81) · No constituye garantía jurídica ni promesa de flujos."
    )


GENERATORS = [
    ("01-vision.svg", fig01),
    ("02-moda.svg", fig02),
    ("03-interoperabilidad.svg", fig03),
    ("04-bases.svg", fig04),
    ("05-formalizacion.svg", fig05),
    ("06-base.svg", fig06),
    ("07-servicios.svg", fig07),
    ("08-armonizacion.svg", fig08),
    ("09-atencion.svg", fig09),
    ("10-fiscal.svg", fig10),
    ("11-aduanas.svg", fig11),
    ("12-discrepancias.svg", fig12),
    ("13-aranceles.svg", fig13),
    ("14-competencias.svg", fig14),
    ("15-pnf.svg", fig15),
    ("16-instrumentos-reforma.svg", fig16),
    ("17-unidad-tributaria.svg", fig17),
    ("18-tesoro-publico.svg", fig18),
    ("19-inversion-previsibilidad.svg", fig19),
]


if __name__ == "__main__":
    for filename, fn in GENERATORS:
        save(filename, fn())
    print(f"OK: {len(GENERATORS)} diagramas vectoriales generados en {OUT}")
