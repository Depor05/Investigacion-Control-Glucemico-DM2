# Scripts del proyecto

Código en Python que permite reproducir todo el análisis desde cero. Ejecutar desde la raíz del repositorio.

| Script | Qué hace | Salidas |
|---|---|---|
| `01_simular_base_datos.py` | Genera la base de datos simulada de 260 pacientes (semilla fija 2026) | `03_base_de_datos/base_dm2_simulada.csv` y `.xlsx` |
| `02_analisis_estadistico.py` | Control de calidad, estadística descriptiva, pruebas de hipótesis, regresión de Poisson con varianza robusta, figuras y Excel | `04_analisis_estadistico/`, `05_resultados/` |
| `03_generar_informe.py` | Construye el informe final en Word y lo convierte a PDF con LibreOffice | `06_informe_final/` |

## Requisitos

```bash
pip install -r requirements.txt
```

Las versiones están fijadas en `requirements.txt` para que la simulación produzca exactamente los mismos datos.

## Ejecución automática

El flujo `.github/workflows/analisis.yml` ejecuta los tres scripts en GitHub Actions cada vez que se modifica
la carpeta `scripts/` y guarda los archivos generados en el repositorio.
