# Estado de producción — Revisión R3.1 (Remediada y aprobada para publicación)

**Fase actual:** G5 + Remediación R3.1 concluidas y verificadas; publicación en GitHub Pages autorizada por el responsable del proyecto.

- **Remediación R3.1 (OBS-07, OBS-08, OBS-09 y Control Editorial Transversal):** Completada y documentada en `docs/MATRIZ_CUMPLIMIENTO_R3_1.md`.
  - OBS-07: jerarquía discursiva centrada en Ing. Román Maniglia, Presidenta Delcy Rodríguez, Plan Venezuela Renace y ENAHP–IUT en los 10 capítulos; Noticias Venevisión conservada únicamente como referencia documental.
  - OBS-08: geometría de `12-discrepancias.svg` (Figura 08.2) y de los 19 diagramas SVG corregida y verificada con `getBBox()` en Chromium (**0 desbordes internos en los 19/19 SVGs**).
  - OBS-09: Cap. 10 reformulado exactamente con la mancheta y los tres párrafos autorizados, eliminando la frase de evaluación curricular no definida y alineando las figuras `14` y `15`.

- **G0 (Recuperación y diagnóstico):** Verificado. Paquete R2 íntegro (`MANIFEST_SHA256.txt`: 58/58 OK) en directorio hermano fuera del repositorio; avances válidos de Codex preservados e integrados.
- **G1 (Dirección artística y sistema visual):** Completado. Tokens R2, 20 iconos SVG originales (`site/assets/iconos/`), 19 diagramas vectoriales editoriales SVG (`site/assets/figuras/`), fuentes variables autoalojadas (`Source Serif 4` y `Source Sans 3` + OFL) y especificación completa en `docs/SISTEMA_DISENO.md`. Sin acceso a Figma; alternativa vectorial editable entregada sin simulación.
- **G2 (Desarrollo científico):** Completado. 10 capítulos íntegros (`editorial/capitulos.json`), 41 turnos de cobertura (`site/datos/cobertura.csv`), 39 afirmaciones trazadas (`site/datos/afirmaciones.csv`), 18 series / 304 observaciones conciliadas con `venezuela_renace_integral.txt` y 3 indicadores del Enfoque 4 con denominadores separados.
- **G3 (Implementación tecnológica):** Completado. 15 páginas HTML estáticas en `site/`, 34 figuras con leyendas de 6 campos, 10 tablas comparativas, explorador interactivo con atajos temáticos y descargas CSV/JSON, reproductor audiovisual con privacidad mejorada e índice de capítulos, y buscador de texto completo (`site/datos/busqueda.json`).
- **G4 (Auditoría integral):** Superado con evidencias reproducibles (`npm test`: `test_datos.py` 3/3 OK, `check.py` PASS con 595 enlaces/anclas válidos, `navegador.mjs` PASS con 45 renderizados reales en Chromium a 1440/768/390 px, 0 errores JS/red/overflow/imágenes, 0 violaciones WCAG AA `axe-core` en 7 páginas y 13 capturas inspeccionadas).
- **G5 (Consolidación):** Completado. `README.md`, `docs/`, `.github/workflows/pages.yml`, registros de continuidad y commit local limpio preparados. No se ejecutó `git push` ni activación pública de Pages.
