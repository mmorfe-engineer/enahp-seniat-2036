# Instrucción de continuidad y recuperación

Trabaja exclusivamente en `~/projects/enahp-seniat-2036` (sin modificar otros repositorios ni `cimap-venezuela-renace`).
El contexto documental maestro está en modo solo lectura en `~/projects/enahp-seniat-2036-context` y nunca debe agregarse a Git ni a `site/`.

Estado actual: fases G0–G5 completadas localmente y verificadas con `npm test` (0 errores, 0 violaciones WCAG AA `axe-core`, 45 renderizados Chromium, 13 capturas en `evidencia/`).

Comandos rápidos de verificación y regeneración:
- `python3 scripts/generar_diagramas.py`
- `python3 scripts/generar_capitulos.py`
- `python3 scripts/edicion.py`
- `npm test`
- `python3 scripts/servir.py`

Antes de cualquier acción remota (`git push` o activación de GitHub Pages), confirmar autorización explícita del titular del repositorio. Consultar `PRODUCTION_STATUS.md`, `DECISION_LOG.md`, `QUALITY_GATES.md`, `BLOCKERS.md` y `docs/INFORME_CIERRE.md`.
