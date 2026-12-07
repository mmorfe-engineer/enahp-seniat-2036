# Puertas de calidad — Evidencias verificadas (R3)

| Puerta | Estado | Evidencia reproducible |
|---|---|---|
| **G0 — Recuperación e integridad** | **PASS** | `sha256sum -c MANIFEST_SHA256.txt` (58/58 OK); 3 logotipos originales idénticos byte a byte; fuentes privadas aisladas fuera del repo. |
| **G1 — Dirección artística** | **PASS (con contingencia Figma)** | `design/TOKENS_R2.json`, `design/figuras.json` (19 SVGs), `design/iconos.json` (20 SVGs), fuentes `woff2` OFL locales y `docs/SISTEMA_DISENO.md`. |
| **G2 — Desarrollo científico** | **PASS** | `tests/test_datos.py` (3/3 OK: 18 series / 304 obs. conciliadas con `venezuela_renace_integral.txt`), citas verificadas literalmente contra `transcripcion_maniglia.md`, 41 turnos (`cobertura.csv`) y 39 afirmaciones (`afirmaciones.csv`). |
| **G3 — Implementación tecnológica** | **PASS** | 15 páginas HTML en `site/`, 34 figuras con leyendas completas, 10 tablas comparativas, buscador (`busqueda.json`), reproductor `youtube-nocookie` y explorador interactivo. |
| **G4 — Auditoría integral** | **PASS** | `tests/check.py` (595 enlaces/anclas válidos, 0 archivos privados); `tests/navegador.mjs` (45 renderizados en Chromium 1440/768/390 px, 0 errores JS/red/overflow/img/svg, `verificarAtlas` PASS, 0 violaciones WCAG AA `axe-core` en 7 páginas, 13 capturas inspeccionadas). |
| **G5 — Consolidación** | **PASS (local)** | `README.md`, `docs/INVENTARIO_VISUAL.md`, `docs/AUDITORIA_INTEGRAL.md`, `docs/INFORME_CIERRE.md`, `.github/workflows/pages.yml` y commit local limpio. Despliegue remoto pendiente de autorización. |
