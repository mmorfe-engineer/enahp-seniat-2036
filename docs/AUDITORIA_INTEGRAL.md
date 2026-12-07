# Auditoría Integral (Científica, Visual, Tecnológica y de Privacidad) — SENIAT 2036 (R3)

**Fecha de corte documental:** 6 de diciembre de 2026  
**Entorno de verificación:** Python 3.14.4 · Node.js v26.1.0 · Playwright Core 1.65.2 · Chromium (Snap) · `axe-core` 4.14.1  
**Evidencia reproducible:** `evidencia/qa-navegador.json` y 13 capturas PNG en `evidencia/`.

---

## 1. Auditoría científica y documental

| Control obligatorio | Resultado | Evidencia verificable |
|---|---|---|
| Integridad del paquete maestro R2 | **PASS** | `sha256sum -c MANIFEST_SHA256.txt`: 58/58 archivos conformes (`exit 0`). |
| Diez capítulos canónicos y límites temporales | **PASS** | `site/datos/indice.json` y `site/capitulos/01.html`–`10.html` reproducen fielmente títulos y minutos de `transcripcion_maniglia.md`. |
| Cobertura de turnos de la entrevista | **PASS** | 41/41 turnos indexados en `site/datos/cobertura.csv`, cada uno enlazado a su ancla `#turno-XXX` en el capítulo correspondiente y al segundo exacto en YouTube. |
| Cotejo literal de citas textuales | **PASS** | Todas las citas de `editorial/capitulos.json` verificadas literalmente contra `transcripcion_maniglia.md` mediante `tests/check.py` y `scripts/enriquecer_editorial.py`. |
| Posiciones presidenciales | **PASS** | Presentadas explícitamente como paráfrasis suministradas (16/08, 08/10 y 27/11/2026), sin atribuir citas textuales no verificadas. |
| 18 series y 304 observaciones baseline | **PASS** | `tests/test_datos.py` (3/3 OK): 88 históricos, 18 estimaciones 2025, 198 proyecciones 2026–2036; conciliación exacta con líneas de `venezuela_renace_integral.txt` (SHA-256 sin alteración en `series.csv` y `series.json`). |
| Indicadores complementarios verificados | **PASS** | Enfoque 4 (p. 27, líneas 691–693: 95 % bancarización, 98 % transacciones bancarias digitales, 11 % efectivo) presentado con denominadores explícitamente separados. |
| Control de cifras ambiguas | **PASS** | «3,7 %» (11:54) y «1.400 millones» (13:32) documentados como menciones con ambigüedad de frecuencia/moneda y excluidos deliberadamente de series estadísticas. |
| Matriz de afirmaciones y evidencias | **PASS** | 39 afirmaciones clasificadas por capítulo en `site/datos/afirmaciones.csv`. |
| Separación de atribuciones y límites normativos | **PASS** | Ninguna reforma anunciada (COT, IVA, ISLR, UT, aranceles, SENIAT App, portal aduanero) se declara vigente; no se afirma derogación de potestades legales de fiscalización. |

---

## 2. Auditoría visual y editorial

| Control visual | Resultado | Evidencia verificable |
|---|---|---|
| Posición canónica de logotipos R2 | **PASS** | ENAHP–IUT + SENIAT 2036 a la izquierda; SENIAT + Venezuela Renace a la derecha; navegación en segunda fila en las 15 páginas HTML. SHA-256 de los 3 archivos idéntico al kit R2. |
| Tipografía y paleta R2 | **PASS** | `Source Serif 4` y `Source Sans 3` autoalojadas (`woff2` + licencias OFL 1.1); paleta `#F9F8F4 / #FFFFFF / #17243A / #27336B / #B72038 / #ECC64A / #167883`. |
| Leyendas obligatorias (6 campos) | **PASS** | 34/34 elementos `<figure>` poseen `<figcaption>` visible (no oculto en tooltips), con Descripción, Claves de lectura, Implicación, Fuente y Naturaleza. |
| Inspección visual real de capturas | **PASS** | Capturas reales inspeccionadas en 1440 px, 768 px y 390 px. Se detectaron y corrigieron durante QA: (1) carga diferida/dimensiones intrínsecas de SVGs en `<img>`, (2) corte de líneas en 19 SVGs sustituido por `textwrap.wrap`, (3) márgenes inferiores en figuras 06/10/18 y (4) columna de turnos de entrevista en móvil 390 px. |
| Figma | **LIMITACIÓN DOCUMENTADA** | Sin conector Figma disponible en este entorno. Se entrega alternativa vectorial completa editable (19 diagramas SVG + 20 iconos SVG + `design/TOKENS_R2.json` + `docs/SISTEMA_DISENO.md`). |

---

## 3. Auditoría tecnológica y de accesibilidad

| Control técnico | Resultado | Detalle real |
|---|---|---|
| Renderizado real en Chromium | **PASS** | 45/45 renderizados (15 páginas HTML × 3 resoluciones: 1440×900, 768×1024 y 390×844) vía servidor HTTP local bajo `/enahp-seniat-2036/`. |
| Errores JS, consola y red | **PASS** | 0 errores de consola, 0 excepciones JS, 0 respuestas HTTP ≥ 400 locales. |
| Desbordamiento horizontal | **PASS** | 0 desbordamientos en las 45 combinaciones página × viewport. |
| Imágenes y SVG | **PASS** | 0 imágenes rotas (`naturalWidth > 0`), 0 SVG con `NaN` o `Infinity`. |
| Enlaces e IDs internos | **PASS** | 595 enlaces y anclas relativos comprobados (`check.py`), 100 % compatibles con subruta `/enahp-seniat-2036/`. |
| Explorador interactivo | **PASS** | `tests/atlas.mjs`: 18 indicadores, 304 filas, slider por teclado, atajos temáticos, fila fuente con signo original y 4 descargas CSV/JSON validadas. |
| Buscador documental | **PASS** | `buscar.html?q=discrepancias` devuelve resultados relevantes sobre `site/datos/busqueda.json` (13 documentos). |
| Integración audiovisual | **PASS** | Enlaces temporales (`?t=812#entrevista` y saltos por capítulo) actualizan estado, URL y montan `youtube-nocookie.com/embed/LJ_hK7-59F0` sin reproducción automática inicial; conserva enlace alternativo directo a YouTube. *Limitación:* no se verificó la reproducción externa en vivo de YouTube desde el entorno de pruebas aislado. |
| Accesibilidad WCAG 2.0 / 2.1 AA (`axe-core`) | **PASS** | **0 violaciones** en las 7 páginas auditadas (`index.html`, `capitulos/02.html`, `capitulos/07.html`, `datos.html`, `biblioteca.html`, `buscar.html`, `fuentes.html`) tras corregir `label-content-name-mismatch` en el índice audiovisual. |

---

## 4. Auditoría de seguridad y privacidad

- **Fuentes privadas aisladas:** `~/projects/enahp-seniat-2036-context/02_FUENTES_PRIVADAS/` permanece completamente fuera del repositorio Git y excluida en `.gitignore`.
- **Presentaciones en custodia:** Ningún archivo `.pdf` ni `.pptx` está incluido en `site/` ni en el árbol Git; el catálogo de `biblioteca.html` informa su estado «En custodia editorial» hasta aprobación de derechos y revisión de notas del ponente.
- **Sin credenciales ni servicios de pago:** 0 claves, 0 tokens, 0 dependencias con telemetría o servicios pagos; todas las fuentes tipográficas y recursos gráficos son locales.
- **Restricciones de publicación respetadas:** No se ejecutó `git push`, no se alteró la visibilidad del repositorio ni se activó públicamente GitHub Pages.
