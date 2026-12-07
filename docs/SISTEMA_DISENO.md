# Sistema de Diseño y Especificación Editorial — SENIAT 2036 (R3)

**Proyecto:** ENAHP–IUT | SENIAT 2036 — La nueva arquitectura tributaria y aduanera de Venezuela  
**Dirección artística:** Editorial de datos institucional (consolidación R2/R3)  
**Estado de Figma:** No conectado en este entorno de ejecución; se entrega alternativa vectorial completa editable (19 diagramas SVG + 20 iconos SVG + tokens JSON + especificación de componentes y handoff HTML/CSS). No se simula ningún archivo Figma.

---

## 1. Referentes metodológicos internacionales (forma, no contenido)

| Referente | Principios adoptados | Delimitación |
|---|---|---|
| **Bloomberg Graphics / Green** | Densidad informativa con claridad visual, anotaciones directas en las series, módulos reutilizables de datos. | Sin marcas, tipografías propietarias ni estética de terminal bursátil. |
| **Financial Times (Visual Vocabulary)** | Selección del tipo de gráfica por mensaje analítico (cambio temporal, comparación de magnitud, composición, divergencia respecto a cero); titulares serif editoriales y datos sans tabulares. | Sin color salmón institucional ni logotipo FT. |
| **Reuters Graphics** | Narrativa visual estructurada, diagramas de capas y carriles (swimlanes), explicación autónoma de cada figura. | Sin recursos gráficos externos ni licencias de terceros. |
| **Our World in Data** | Arquitectura por niveles (5 claves → 10 capítulos → explorador → metodología), descargas CSV/JSON y trazabilidad a fuente primaria. | Sin datos externos al corpus autorizado. |
| **FMI Data Mapper** | Separación estricta de serie, unidad, período y naturaleza (histórico / estimación / proyección). | Sin importación de series del FMI ni inferencia de respaldo oficial. |

---

## 2. Foundations y Design Tokens (`design/TOKENS_R2.json`)

### Paleta cromática (verificada para objetivo WCAG AA)

| Token | Hex | Uso semántico | Combinación accesible |
|---|---|---|---|
| `--paper` | `#F9F8F4` | Papel editorial de fondo | Con `--ink` (`#17243A`): contraste > 14:1 |
| `--white` | `#FFFFFF` | Cabecera, figuras, gráficas, tablas y footer | Con `--ink` y `--navy`: contraste > 11:1 |
| `--ink` | `#17243A` | Tinta editorial principal y encabezados | Texto cuerpo y titulares |
| `--navy` | `#27336B` | Identidad institucional, enlaces y series históricas | Sobre `--white` y `--paper`: contraste > 10:1 |
| `--red` | `#B72038` | Acento editorial, énfasis de transformación y estado activo | Sobre `--white` y `--paper`: contraste > 5.7:1 |
| `--teal` | `#167883` | Lectura académica, proyecciones 2026–2036 y asesoría | Sobre `--white`: contraste > 5.1:1 |
| `--yellow` | `#ECC64A` | Marcador de estimación 2025 y acento gráfico únicamente | **Prohibido como texto sobre blanco**; usar siempre con `--ink` |
| `--muted` | `#465369` | Texto secundario, etiquetas y ejes de gráficas | Sobre `--white` y `--paper`: contraste > 7.4:1 |
| `--line` | `#C6CCD4` | Reglas finas, cuadrículas y bordes estructurales | Separación sin sombras pesadas |

### Tipografía

- **Titulares y cifras destacadas:** `Source Serif 4` (autoalojada en `site/assets/tipos/source-serif-4.woff2` + `source-serif-4-italic.woff2`, licencia SIL OFL 1.1 incluida). Fallback: `Georgia, serif`.
- **Cuerpo, navegación y datos:** `Source Sans 3` (autoalojada en `site/assets/tipos/source-sans-3.woff2`, licencia SIL OFL 1.1 incluida). Fallback: `Inter, system-ui, sans-serif`.
- **Números:** `font-variant-numeric: tabular-nums` en todo el sitio para alineación vertical en tablas y ejes.
- **Medida de lectura narrativa:** máximo `72–78 ch` con interlineado `1.52–1.65`.

### Retícula y puntos de ruptura

- **Ancho máximo:** `1320 px` (`--gutter: clamp(18px, 4vw, 64px)`).
- **Escritorio (`1440 px`):** 12 columnas. Portada asimétrica 8 + 4; capítulos con índice lateral fijo (240 px) + cuerpo editorial + figuras anchas.
- **Tableta (`768 px`):** 8 columnas; adaptación fluida sin desbordamiento.
- **Móvil (`390 px`):** 4 columnas; lectura lineal, cabecera compacta conservando los 3 logotipos originales en su posición canónica.

---

## 3. Branding de cabecera y pie institucional

1. **Izquierda:** Logotipo original `ENAHP–IUT` (`enahp.webp`) separado por regla fina vertical de la marca editorial `SENIAT 2036 · Investigación en ciencias fiscales`.
2. **Derecha:** Logotipos originales `SENIAT` (`seniat.webp`) y `Venezuela Renace` (`venezuela-renace.jpg`) agrupados sin deformación.
3. **Segunda línea:** Navegación principal limpia sobre regla superior e inferior (`Portada`, `Investigación`, `Entrevista`, `Fiscal asesor`, `Atlas económico`, `Biblioteca`, `Metodología`, `Buscar`).
4. **Footer:** Preserva el orden estricto de autoría — **Dr. Félix Naranjo Flores** (Director General de la ENAHP–IUT) seguido de **Martin Morfe .°.** (Planificación, Gestión y Desarrollo de Proyectos · Autor, investigador y desarrollador de la plataforma) — junto con la identificación institucional de la ENAHP–IUT y el Ministerio del Poder Popular de Economía y Finanzas, y la advertencia explícita de edición académica independiente del portal oficial del SENIAT.

---

## 4. Biblioteca de componentes (HTML/CSS/JS)

- **Cabecera institucional y navegación** (`scripts/edicion.py`, `.top`, `.masthead`, `.topnav`)
- **Portada editorial asimétrica y cinco claves** (`.cover`, `.front-figure`, `.keys`)
- **Reproductor audiovisual con privacidad mejorada y salto por minuto** (`#entrevista`, `.audio-layout`, `site.js`)
- **Índice de capítulos y navegación lateral** (`.chapter-index`, `.chapter-layout`, `.sidebar`, `.pager`)
- **Extractos textuales con marca de turno y enlace audiovisual** (`.quote-block`, `.transcript-turns`)
- **Panel de contexto de 3 pilares** (Venezuela Renace / Orientación presidencial / Lectura ENAHP)
- **Marco de figura estadística y conceptual** (`.data-figure`, `.diagram-figure`) con leyenda obligatoria de 6 campos (Título, Descripción, Claves de lectura, Implicación, Fuente, Naturaleza)
- **Tablas comparativas y tablas de datos accesibles** (`.table-scroll`, `<details>`)
- **Bloques de evaluación, implicaciones institucionales, PNF y conclusiones** (`.implications-grid`, `.eval-box`, `.conclusion-box`)
- **Explorador estadístico interactivo** (`datos.html`, `explorer.js`, `atlas.css`) con filtro de serie, rango de años, teclado accesible, lectura en vivo (`aria-live`), fila fuente con signo original y descarga CSV/JSON.

---

## 5. Gramática de visualización económica

- **Datos históricos (hasta 2024):** trazo continuo `#27336B` con marcadores circulares rellenos.
- **Estimación oficial (2025):** marcador en rombo `#ECC64A` con borde `#17243A` (nunca texto amarillo sobre blanco).
- **Proyecciones oficiales (2026–2036):** trazo discontinuo `#167883` sobre banda sutil de proyección con marcadores circulares huecos.
- **Línea base:** eje cero siempre explícito; en series con valores negativos (`primary_usd`, `fdi`) la línea de cero se resalta y diferencia visualmente el tramo deficitario/negativo del positivo.
- **Inflación (Cap. 06):** presentación en doble panel (2019–2024 vs 2025–2036) para evitar que la escala de hiperinflación (9.585 %) oculte la trayectoria proyectada (475 % → 24 %).
- **Indicadores de digitalización (Cap. 02 — Enfoque 4):** barras horizontales separadas con declaración explícita de universos distintos (95 % acceso bancario, 98 % transacciones bancarias digitales, 11 % pagos totales en efectivo), sin sumarlos ni mezclar denominadores.

---

## 6. Inventarios vectoriales editables

- **Iconografía:** 20 pictogramas SVG originales en `site/assets/iconos/` (grilla 24×24, trazo uniforme `1.6px`, inventario en `design/iconos.json`).
- **Diagramas complejos:** 19 diagramas vectoriales SVG editoriales en `site/assets/figuras/` (`viewBox="0 0 860 H"`, generados reproduciblemente por `scripts/generar_diagramas.py`, inventario en `design/figuras.json`).
