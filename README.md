# ENAHP–IUT | SENIAT 2036
## La nueva arquitectura tributaria y aduanera de Venezuela

![Plataforma estática](https://img.shields.io/badge/Plataforma-HTML5%20%7C%20CSS3%20%7C%20JS%20%7C%20SVG-27336B)
![Documentación](https://img.shields.io/badge/Investigaci%C3%B3n-10%20cap%C3%ADtulos%20%7C%2018%20series%20%7C%20304%20obs.-167883)
![Biblioteca visual](https://img.shields.io/badge/Visualizaci%C3%B3n-19%20diagramas%20SVG%20%7C%2020%20iconos-B72038)
![Pruebas locales](https://img.shields.io/badge/QA%20local-Playwright%20%7C%20axe--core%20%7C%20unittest-17243A)
![Publicación](https://img.shields.io/badge/GitHub%20Pages-Preparado%20(despliegue%20manual)-465369)

> **Investigación académica en ciencias fiscales, fortalecimiento institucional y formación profesional.**  
> Edición académica independiente; no es un portal oficial del SENIAT ni una publicación gubernamental ratificada.  
> **Corte documental:** 6 de diciembre de 2026.

![Portada de la plataforma SENIAT 2036 en escritorio (1440 px)](evidencia/portada-1440.png)

---

## Contexto académico y propósito

Este proyecto nace en el marco del cierre del **Programa Nacional de Formación (PNF)** de la **Escuela Nacional de Administración y Hacienda Pública — Instituto Universitario de Tecnología (ENAHP–IUT)**, concebido desde el fortalecimiento institucional del SENIAT.

El planteamiento del **Dr. Félix Naranjo Flores**, Director General de la ENAHP–IUT, sitúa a los participantes frente a la transformación de la administración tributaria y aduanera expresada por el superintendente del SENIAT, **Ing. Román Maniglia**, el 2 de diciembre de 2026: el paso de un perfil con predominio de actuación de campo hacia un **fiscal asesor desde el SENIAT**, apoyado en interoperabilidad institucional, cruce de bases de datos, flujos financieros, digitalización y orientación al contribuyente.

La plataforma funciona simultáneamente como publicación económica especializada, investigación académica, atlas estadístico, centro documental e instrumento de formación en ciencias fiscales.

---

## Arquitectura conceptual

```mermaid
flowchart TD
    A["1. Dirección política<br/>Ejecutivo Nacional · Presidenta Delcy Rodríguez<br/>(Paráfrasis suministradas: 16/08, 08/10 y 27/11/2026)"]
    B["2. Marco económico nacional<br/>Plan Venezuela Renace 2026–2036<br/>(Políticas 1.8–1.10, 2.2–2.3, Enfoque 4 y Tablas 27–30)"]
    C["3. Línea discursiva tributaria y aduanera<br/>SENIAT · Ing. Román Maniglia<br/>(Entrevista Noticias Venevisión, 02/12/2026 · 24:58)"]
    D["4. Interpretación académica y formación<br/>ENAHP–IUT · Ciencias Fiscales y PNF<br/>(Análisis económico, trazabilidad y perfil del fiscal asesor)"]

    A --> B --> C --> D
```

Cada nivel conserva su ámbito y naturaleza de evidencia: no se atribuyen al Plan medidas operativas no contenidas en él, no se presentan anuncios como normas vigentes ni se convierten recomendaciones académicas en procedimientos oficiales.

---

## Capturas reales de la plataforma

| Capítulo 07 — Del fiscal de campo al fiscal asesor (1440 px) | Atlas económico — Explorador estadístico (1440 px) |
|---|---|
| ![Capítulo 07 — El fiscal asesor](evidencia/cap07-fiscal-asesor-1440.png) | ![Explorador estadístico](evidencia/explorador-1440.png) |

Capturas adicionales disponibles en [`evidencia/`](evidencia/) para escritorio (`1440 px`), tableta (`768 px`) y móvil (`390 px`).

---

## Índice de los diez capítulos de investigación

| Cap. | Tramo | Tema editorial | Sección canónica de la entrevista | Recursos visuales principales |
|---:|---|---|---|---|
| **01** | `00:00–00:42` | Dirección económica | Introducción a la entrevista con Román Maniglia sobre el Plan Venezuela Renace | 2 gráficas fiscales (`non_oil_pct`, `non_oil_usd`) · Diagrama 01 · Tabla 1.1 |
| **02** | `00:42–03:18` | MODA e interoperabilidad | Modernización tributaria, cruce de datos con bancos y SAREN y fin de trabas | Gráfica Enfoque 4 (95/98/11 %) · Diagramas 02, 03 y 04 · Tabla 2.1 |
| **03** | `03:18–06:11` | Reforma y formalización | Reforma fiscal no punitiva, rebaja de cargas y eliminación de máquinas fiscales | 3 gráficas (`vat/income/tariff %`, composición USD, `non_oil_real`) · Diagramas 05, 16 y 06 · Tabla 3.1 |
| **04** | `06:11–09:28` | Servicios digitales | Ampliación de la base tributaria, fallas eléctricas y app gratuita del SENIAT | Diagrama 07 (SENIAT App) · Tabla 4.1 |
| **05** | `09:28–11:28` | Armonización tributaria | Armonización tributaria municipal y nueva cultura tributaria para 2027 | Diagrama 08 (matriz territorial) · Tabla 5.1 |
| **06** | `11:28–13:29` | Unidad tributaria | Brecha cambiaria, cobros en euros y actualización de la unidad tributaria | Gráfica doble panel `inflation` · Diagrama 17 · Tabla 6.1 |
| **07** | `13:29–17:04` | **El fiscal asesor** | Crecimiento de la recaudación, destino de los fondos y cultura de pago | Gráfica divergente `primary_usd` · Diagramas 10, 09 y 18 · Tabla 7.1 |
| **08** | `17:04–21:13` | Aduanas y libros claros | Formalización de comercios, digitalización aduanera y libros claros | Diagramas 11 (90 %/10 %) y 12 (libros claros) · Tabla 8.1 |
| **09** | `21:13–23:59` | Aranceles y comercio exterior | Aranceles de importación, uso de máquinas fiscales y rebaja de impuestos | 3 gráficas (`exports/imports`, no hidroc., `tariff_usd`) · Diagrama 13 · Tabla 9.1 |
| **10** | `23:59–24:58` | Inversión y formación | Mensaje final a inversionistas y cierre de la entrevista | 2 gráficas (`fdi`, `gdp`) · Diagramas 19, 14 (9 competencias) y 15 (ruta PNF) · Tabla 10.1 |

---

## Inventario estadístico y trazabilidad

Todas las cifras provienen exclusivamente del corpus autorizado (*Plan Venezuela Renace*, noviembre de 2026) y conservan tabla, página, línea de procedencia, unidad y naturaleza (**88 históricas**, **18 estimaciones oficiales 2025** y **198 proyecciones oficiales 2026–2036**):

| Tabla | Página | Series conciliadas en `site/datos/series.csv` y `series.json` | Cobertura | Obs. |
|---:|---:|---|---|---:|
| **27** | 92 | PIB nominal, PIB real no hidrocarburífero (2012=100), Inflación IPC (fin de período) | 2019–2036 | 54 |
| **28** | 93 | Ingresos no hidroc., IVA, ISLR, Aranceles, Otros y Saldo primario del sector público (USD MMM eq.) | 2021–2036 | 96 |
| **29** | 94 | Ingresos no hidroc., IVA, ISLR y Aranceles (% del PIB) | 2021–2036 | 64 |
| **30** | 95 | Exportaciones e importaciones totales y no hidroc., e IED neta (USD MMM) | 2019–2036 | 90 |
| **Total** | — | **18 series baseline (SHA-256 conciliado)** + **3 indicadores Enfoque 4 (p. 27, universos separados)** | **2019–2036** | **304** |

Matrices documentales adicionales:
- [`site/datos/cobertura.csv`](site/datos/cobertura.csv): 41 turnos de habla indexados (00:00–24:58) enlazados a capítulos y minutos de YouTube.
- [`site/datos/afirmaciones.csv`](site/datos/afirmaciones.csv): 39 afirmaciones clasificadas con fuente primaria, localizador y control científico.

---

## Sistema de diseño, arquitectura y organización

- **Dirección artística:** Editorial de datos institucional inspirada metodológicamente en Bloomberg Graphics, Financial Times (*Visual Vocabulary*), Reuters Graphics, Our World in Data e IMF Data Mapper, con identidad académica propia.
- **Tipografía:** `Source Serif 4` y `Source Sans 3` autoalojadas en `site/assets/tipos/` con licencias SIL OFL 1.1 y cifras tabulares (`tabular-nums`).
- **Paleta R2:** Papel `#F9F8F4`, blanco `#FFFFFF`, tinta `#17243A`, azul institucional `#27336B`, rojo `#B72038`, verde analítico `#167883`, amarillo acento `#ECC64A`, líneas `#C6CCD4` y texto secundario `#465369`.
- **Arquitectura web:** Sitio 100 % estático en `site/` sin dependencias de ejecución en cliente, con rutas relativas compatibles con `https://mmorfe-engineer.github.io/enahp-seniat-2036/`.

```text
enahp-seniat-2036/
├── .github/workflows/pages.yml   # Verificación automática y despliegue manual de site/
├── design/                       # Tokens R2 (JSON) e inventarios de figuras e iconos
├── docs/                         # Auditorías, sistema de diseño, datos e informe de cierre
├── editorial/                    # Fuente estructurada de los diez capítulos
├── evidencia/                    # 13 capturas reales (1440/768/390 px) y qa-navegador.json
├── scripts/                      # Generación reproducible de diagramas, capítulos y servidor local
├── site/                         # Árbol estático único autorizado para publicación en Pages
│   ├── assets/                   # CSS, JS, logotipos originales, fuentes, 19 diagramas y 20 iconos
│   ├── capitulos/                # 01.html .. 10.html
│   ├── datos/                    # series.csv, series.json, cobertura.csv, afirmaciones.csv, indice.json, busqueda.json
│   └── *.html                    # index.html, datos.html, biblioteca.html, buscar.html, fuentes.html
└── tests/                        # test_datos.py, check.py, atlas.mjs y navegador.mjs
```

---

## Instalación, ejecución local y pruebas

### Requisitos
- Python 3.12+
- Node.js 20+ (solo para pruebas automatizadas de navegador)
- Chromium o instalación de `playwright-core` para la batería visual/WCAG

### Servir la plataforma localmente bajo la subruta de Pages

```bash
python3 scripts/servir.py
# Abrir: http://127.0.0.1:8036/enahp-seniat-2036/
```

### Regenerar diagramas, capítulos y buscador

```bash
python3 scripts/generar_diagramas.py
python3 scripts/generar_capitulos.py
python3 scripts/edicion.py
```

### Ejecutar todas las pruebas automatizadas

```bash
npm ci
npm test
```

La batería ejecuta sucesivamente:
1. `python3 -m unittest discover -s tests` — conciliación de las 18 series y 304 observaciones (`tests/test_datos.py`).
2. `python3 tests/check.py` — validación de las 15 páginas HTML, 34 figuras con leyenda, 595 enlaces/anclas internos, cobertura, afirmaciones, SVGs y privacidad.
3. `node tests/navegador.mjs` — 45 renderizados reales en Chromium (1440, 768 y 390 px), pruebas interactivas del atlas (`tests/atlas.mjs`), buscador, reproductor audiovisual y auditoría WCAG 2.0/2.1 AA con `axe-core`.

---

## Documentación técnica y auditorías

- [`docs/SISTEMA_DISENO.md`](docs/SISTEMA_DISENO.md) — Sistema de diseño, tokens R2, componentes y handoff vectorial (con contingencia explícita ante ausencia de conector Figma).
- [`docs/DATOS.md`](docs/DATOS.md) — Auditoría estadística de las 18 series y 304 observaciones.
- [`docs/INVENTARIO_VISUAL.md`](docs/INVENTARIO_VISUAL.md) — Inventario de los 19 diagramas SVG, 15 gráficas estadísticas y 20 iconos.
- [`docs/AUDITORIA_INTEGRAL.md`](docs/AUDITORIA_INTEGRAL.md) — Resultados verificados de auditoría científica, visual, tecnológica y de privacidad.
- [`docs/INFORME_CIERRE.md`](docs/INFORME_CIERRE.md) — Informe ejecutivo de cierre e instrucciones finales de publicación.

---

## Autoría, fuentes y estado de publicación

- **Dr. Félix Naranjo Flores** — Director General de la ENAHP–IUT.
- **Martin Morfe .°.** — Planificación, Gestión y Desarrollo de Proyectos · Autor, investigador y desarrollador de la plataforma.
- **Institución:** Escuela Nacional de Administración y Hacienda Pública — Instituto Universitario de Tecnología (ENAHP–IUT) · Ministerio del Poder Popular de Economía y Finanzas.
- **Fuentes principales:** Entrevista de Noticias Venevisión al Ing. Román Maniglia (`https://www.youtube.com/watch?v=LJ_hK7-59F0`, 02/12/2026, 24:58), Plan *Venezuela Renace* (noviembre de 2026) y síntesis suministradas de posiciones presidenciales (16/08, 08/10 y 27/11/2026).
- **Estado del proyecto:** Producción local completa (G0–G5 verificados). Las fuentes privadas y las presentaciones PDF/PPTX permanecen excluidas del repositorio. La publicación remota en `https://mmorfe-engineer.github.io/enahp-seniat-2036/` queda preparada mediante despliegue manual en GitHub Actions, sujeta a autorización expresa del titular del repositorio.
