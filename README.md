# Red Nacional de Conocimiento del Riesgo

Página de inicio de la Red Nacional de Conocimiento del Riesgo, iniciativa de la Subdirección para el Conocimiento del Riesgo (UNGRD) y el Programa de las Naciones Unidas para el Desarrollo (PNUD).

**Sitio:** <https://scr-ungrd.github.io/red-nacional-conocimiento/>

Contenido: presentación de la Red, cifras de los ocho laboratorios territoriales (asistentes, instituciones, territorios y tipo de actor) con fotografías de cada encuentro, y la agenda común de los laboratorios.

## Uso local

```bash
quarto preview
```

Las fotos originales van en `images/talleres/<regional>/` (no se versionan). `python3 scripts/fotos.py` genera las versiones web en `images/talleres/web/` y actualiza los carruseles de `index.qmd`.

Cada push a `main` publica el sitio en GitHub Pages mediante GitHub Actions.
