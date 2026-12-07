# Inventario de Visualizaciones, Diagramas, Iconografía y Tablas — SENIAT 2036 (R3)

**Total de figuras con leyenda obligatoria en la plataforma:** 34 figuras (1 portada + 1 explorador + 13 gráficas estadísticas integradas en capítulos + 19 diagramas vectoriales conceptuales) + 10 tablas comparativas editoriales + 20 iconos vectoriales originales.

---

## 1. Biblioteca de 19 diagramas vectoriales conceptuales (`site/assets/figuras/`)

Generados de forma reproducible mediante `scripts/generar_diagramas.py` (formato SVG editable, `viewBox="0 0 860 H"`, paleta R2 y tipografía Source Serif 4 / Source Sans 3).

| ID | Archivo SVG | Capítulo | Tipo de diagrama | Título |
|---:|---|---:|---|---|
| 01 | `01-vision.svg` | 01 | Arquitectura por capas | Cuatro planos de la dirección económica y fiscal |
| 02 | `02-moda.svg` | 02 | Pilares analíticos | MODA SENIAT: modernizar, digitalizar y automatizar |
| 03 | `03-interoperabilidad.svg` | 02 | Red institucional | Ecosistema conceptual de interoperabilidad: banca, SAREN y SENIAT |
| 04 | `04-bases.svg` | 02 | Arquitectura por estratos | Arquitectura conceptual de bases de datos y detección de discrepancias |
| 05 | `05-formalizacion.svg` | 03 | Transformación de costos | Reducción de barreras burocráticas y costos fijos de entrada |
| 06 | `06-base.svg` | 03 | Mapa de relaciones | Ampliación de la base de contribuyentes y relación con la recaudación |
| 07 | `07-servicios.svg` | 04 | Ecosistema digital | Ecosistema anunciado de servicios digitales y SENIAT App |
| 08 | `08-armonizacion.svg` | 05 | Matriz territorial multinivel | Armonización tributaria territorial y carga acumulada |
| 09 | `09-atencion.svg` | 07 | Carriles de proceso (Swimlane) | Nueva dinámica de atención institucional: cruce, diálogo y documentación |
| 10 | `10-fiscal.svg` | 07 | Comparación de paradigmas | Transformación del paradigma: del fiscal de campo al fiscal asesor |
| 11 | `11-aduanas.svg` | 08 | Infografía proporcional | Digitalización aduanera anunciada: meta 90 % digital y 10 % físico (1T 2027) |
| 12 | `12-discrepancias.svg` | 08 | Árbol analítico | Gestión de discrepancias y alcance de «libros claros» |
| 13 | `13-aranceles.svg` | 09 | Matriz analítica | Relaciones diferenciadas entre comercio exterior, aranceles y facturación |
| 14 | `14-competencias.svg` | 10 | Matriz de competencias | Matriz de nueve competencias del nuevo perfil del fiscal asesor |
| 15 | `15-pnf.svg` | 10 | Secuencia cíclica | Ruta propuesta de fortalecimiento del Programa Nacional de Formación (PNF) |
| 16 | `16-instrumentos-reforma.svg` | 03 | Mapa normativo y consultas | Instrumentos legales en revisión anunciada y mesas de consulta sectorial |
| 17 | `17-unidad-tributaria.svg` | 06 | Mapa de dependencias | Inflación, brecha cambiaria y actualización de la Unidad Tributaria |
| 18 | `18-tesoro-publico.svg` | 07 | Circuito fiscal | Cultura de pago, Tesoro Nacional y financiamiento de bienes públicos |
| 19 | `19-inversion-previsibilidad.svg` | 10 | Mapa de condiciones | Previsibilidad tributaria, clima de inversión y horizonte Venezuela Renace |

---

## 2. Gráficas estadísticas económicas (SVG generadas desde datos verificados)

| Ubicación | Código | Tipo visual | Serie(s) / Fuente |
|---|---|---|---|
| Portada (`index.html`) | Figura P | Serie temporal anotada | `non_oil_pct` (Tabla 29, p. 94) |
| Explorador (`datos.html`) | Figura A1 | Serie interactiva con teclado y filtros | 18 series / 304 observaciones (Tablas 27–30, pp. 92–95) |
| Cap. 01 (`01.html`) | Figura 01.1 | Serie temporal anotada | `non_oil_pct` (% PIB, 2021–2036) |
| Cap. 01 (`01.html`) | Figura 01.2 | Serie temporal anotada | `non_oil_usd` (USD MMM eq., 2021–2036) |
| Cap. 02 (`02.html`) | Figura 02.1 | Barras horizontales con universos separados | Enfoque 4: 95 % bancarización, 98 % digital bancaria, 11 % efectivo (p. 27) |
| Cap. 03 (`03.html`) | Figura 03.1 | Multiserie comparativa | `vat_pct`, `income_pct`, `tariff_pct` (% PIB, 2021–2036) |
| Cap. 03 (`03.html`) | Figura 03.2 | Barras horizontales agrupadas (desde cero) | Composición USD MMM eq. 2025 E vs. 2036 P (`vat_usd`, `tariff_usd`, `income_usd`, `other_usd`) |
| Cap. 03 (`03.html`) | Figura 03.3 | Serie temporal de volumen | `non_oil_real` (Índice 2012=100, 2019–2036) |
| Cap. 06 (`06.html`) | Figura 06.1 | Doble panel en escalas separadas | `inflation` (IPC fin de período: Panel A 2019–2024; Panel B 2025–2036) |
| Cap. 07 (`07.html`) | Figura 07.1 | Serie divergente con línea cero | `primary_usd` (Saldo primario del sector público, 2021–2036) |
| Cap. 09 (`09.html`) | Figura 09.1 | Multiserie comercial | `exports`, `imports` (Exportaciones e importaciones de bienes, 2019–2036) |
| Cap. 09 (`09.html`) | Figura 09.2 | Multiserie no hidrocarburífera | `non_oil_exports`, `non_oil_imports` (2019–2036) |
| Cap. 09 (`09.html`) | Figura 09.3 | Serie fiscal aduanera | `tariff_usd` (Ingresos por aranceles de importación, 2021–2036) |
| Cap. 10 (`10.html`) | Figura 10.1 | Serie divergente con línea cero | `fdi` (IED neta, 2019–2036) |
| Cap. 10 (`10.html`) | Figura 10.2 | Serie macroeconómica | `gdp` (PIB nominal USD MMM, 2019–2036) |

---

## 3. Biblioteca de 20 iconos vectoriales (`site/assets/iconos/`)

Conjunto original en grilla 24×24 px (trazo uniforme `1.6px`, inventario en `design/iconos.json`):
`aduana`, `atencion`, `banca`, `bases-datos`, `buscar`, `comercio`, `datos`, `descarga`, `digital`, `facturacion`, `fiscal`, `formacion`, `fuente`, `indice`, `interoperabilidad`, `legislacion`, `pagos`, `registro`, `reproducir`, `tributos`.
