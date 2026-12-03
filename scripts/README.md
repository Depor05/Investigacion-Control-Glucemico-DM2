# Scripts del proyecto

Código en Python que permite reproducir todo el análisis desde cero. Ejecutar desde la raíz del repositorio, en este orden.

| Script | Qué hace | Salidas |
|---|---|---|
| `01_simular_base_datos.py` | Genera la base de datos simulada de 260 pacientes (semilla fija 2026) | `03_base_de_datos/` (CSV y Excel) |
| `02_analisis_estadistico.py` | Control de calidad, estadística descriptiva, pruebas de hipótesis, regresión de Poisson con varianza robusta, Excel de análisis y figuras finales | `04_analisis_estadistico/Analisis_estadistico_DM2.xlsx`, `05_resultados/` |
| `02b_graficos_descriptivos.py` | Gráficos del análisis descriptivo: barras de frecuencias, histogramas y diagramas de caja | `04_analisis_estadistico/graficos/` |
| `03_actualizar_informe.py` | Actualiza las figuras del informe final de los alumnos y lo exporta a PDF con LibreOffice | `06_informe_final/` |

## Requisitos

```bash
pip install -r requirements.txt
```

Las versiones están fijadas en `requirements.txt` para que la simulación produzca exactamente los mismos datos.

## Ejecución automática

El flujo `.github/workflows/analisis.yml` ejecuta los scripts en GitHub Actions cada vez que se modifica la
carpeta `scripts/` o se sube una nueva versión del informe en Word, y guarda los archivos generados en el
repositorio con el usuario **Depor05**.
