# Registro de decisiones (R2.1 → R3)

1. **Autonomía R3:** Se ejecutó el ciclo integral G0–G5 sin detenciones intermedias, preservando todas las restricciones de fuentes, privacidad y prohibición de publicación remota sin orden final.
2. **Continuidad sobre trabajo de Codex:** Se conservaron íntegros los activos válidos de Codex (`series.csv`, `series.json` con SHA-256 intactos, `test_datos.py`, `atlas.mjs`, `servir.py`, `edicion.py`, `explorer.js`, fuentes `woff2` locales, logotipos originales y textos base de `editorial/capitulos.json`).
3. **Alternativa vectorial ante ausencia de Figma:** Al no existir conector Figma en el entorno, se produjo una biblioteca reproducible de 19 diagramas editoriales SVG (`scripts/generar_diagramas.py`) + 20 iconos SVG + `docs/SISTEMA_DISENO.md`, declarando explícitamente el bloqueo de Figma sin simular archivos.
4. **Cobertura completa de los 18+ diagramas y gráficas económicas:** Se añadieron los diagramas 16 (instrumentos de reforma), 17 (realidad monetaria y UT), 18 (circuito del Tesoro Nacional) y 19 (condiciones de inversión), además de gráficas SVG generadas directamente desde `series.json` (incluyendo doble panel para inflación en Cap. 06, barras agrupadas USD en Cap. 03 y barras con universos separados para Enfoque 4 en Cap. 02).
5. **Navegación principal:** Se incorporó acceso directo a «Fiscal asesor» (`capitulos/07.html`) en la barra superior como protagonista institucional de la investigación, manteniendo la segunda línea limpia en 1440/768/390 px.
6. **Correcciones derivadas de QA real (G4):**
   - Se fijaron dimensiones `width`/`height` intrínsecas en los 19 SVGs y decodificación inmediata para garantizar renderizado sin colapso ni diferimiento en Chromium.
   - Se reemplazó el corte fijo de texto por `textwrap.wrap` en los 19 SVGs y se ampliaron márgenes inferiores en figuras 06, 10 y 18.
   - Se ajustó la grilla móvil (≤600 px) de los turnos de entrevista en `capitulo.css` para lectura a ancho completo.
   - Se corrigió el nombre accesible de los enlaces del índice audiovisual (`index.html`) para lograr 0 violaciones `axe-core` WCAG 2.0/2.1 AA.
   - Se configuró `downloadsPath` en `test-results/downloads` dentro de `tests/navegador.mjs` para compatibilidad con Chromium bajo Snap.
7. **Custodia de presentaciones y fuentes privadas:** `02_FUENTES_PRIVADAS/` y los archivos PDF/PPTX permanecen fuera del repositorio y de `site/`; `biblioteca.html` ofrece su ficha de catálogo en estado «En custodia editorial».
