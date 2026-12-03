# Factores asociados al control glucémico inadecuado en pacientes con diabetes mellitus tipo 2 – Lima, 2026

> **Proyecto académico** del curso Sistematización y métodos estadísticos (Universidad Privada San Juan Bautista).
> La base de datos es **simulada** con fines exclusivamente educativos: no contiene información de pacientes reales
> y sus resultados no deben usarse para tomar decisiones clínicas.

## Autores

**Universidad Privada San Juan Bautista** – Facultad de Ciencias de la Salud – Escuela Profesional de Medicina Humana
**Asignatura:** Sistematización y métodos estadísticos – **Ciclo:** V – Lima, Perú, 2026

**Docente de la asignatura:** Castro Lopez, Segundo Vicente

**Alumnos:**
- Lovon Ventura, Carla Fernanda
- Medrano Flores, Ruddy Isabel
- Franco Lobaton, Summy Zaray
- Pichihua Romero, Erick Efrain

## Descripción del proyecto

Estudio **observacional, analítico y de corte transversal** que documenta, de forma reproducible, todo el proceso
de una investigación en estadística médica: protocolo, instrumento de recolección, base de datos, análisis
descriptivo e inferencial, resultados, informe final y referencias.

**Pregunta de investigación:** ¿Cuáles son los factores asociados al control glucémico inadecuado (HbA1c ≥ 7 %)
en pacientes con diabetes mellitus tipo 2 (DM2) atendidos en consultorio externo de un hospital público de Lima
Metropolitana en 2026?

## Objetivo general

Determinar la prevalencia de control glucémico inadecuado y sus factores asociados en pacientes con DM2 atendidos
en consultorio externo de un hospital público de Lima Metropolitana, 2026.

## Objetivos específicos

- Estimar la prevalencia de control glucémico inadecuado según la meta de HbA1c < 7 % (ADA 2026).
- Describir las características sociodemográficas y clínicas de los pacientes.
- Evaluar la asociación entre la adherencia al tratamiento (test de Morisky-Green) y el control glucémico.
- Evaluar la asociación de la actividad física, el tipo de tratamiento, el tiempo de enfermedad y el estado
  nutricional con el control glucémico.
- Estimar razones de prevalencia ajustadas mediante regresión de Poisson con varianza robusta.

## Metodología (resumen)

| Aspecto | Detalle |
|---|---|
| Diseño | Observacional, analítico, transversal |
| Población | Adultos con DM2 en consultorio externo de endocrinología |
| Muestra | 260 pacientes (proporción esperada 68 %, precisión 6 %, pérdidas 10 %) |
| Variable dependiente | Control glucémico: adecuado (HbA1c < 7 %) / inadecuado (HbA1c ≥ 7 %) |
| Instrumento | Ficha de recolección de datos + test de Morisky-Green-Levine |
| Análisis | Frecuencias, medidas de resumen, chi cuadrado, t de Student, U de Mann-Whitney, Poisson con varianza robusta |
| Software | Python 3 (pandas, SciPy, matplotlib) y Excel |

## Resultados principales

- **Prevalencia de control inadecuado: 63.5 %** (165 de 260; IC 95 %: 57.5–69.1 %). HbA1c media: 7.38 %.
- Factores asociados en el modelo ajustado (razón de prevalencia ajustada, IC 95 %):
  - **No adherencia al tratamiento:** RPa 1.75 (1.43–2.15)
  - **Inactividad física:** RPa 1.43 (1.16–1.76)
  - **Uso de insulina:** RPa 1.26 (1.07–1.48)
- Sexo, edad, estado nutricional, hipertensión y tiempo de enfermedad no mostraron asociación significativa.

![Distribución de la HbA1c](05_resultados/figuras/fig1_distribucion_hba1c.png)

![Factores asociados al control inadecuado](05_resultados/figuras/fig4_forest_rp_ajustadas.png)

El detalle está en [05_resultados](05_resultados/) y en el [informe final](06_informe_final/).

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| [01_protocolo](01_protocolo/) | Planteamiento del problema, objetivos, justificación, hipótesis y metodología |
| [02_instrumentos](02_instrumentos/) | Ficha de recolección, test de Morisky-Green y diccionario de variables |
| [03_base_de_datos](03_base_de_datos/) | Base de datos simulada en Excel y CSV |
| [04_analisis_estadistico](04_analisis_estadistico/) | Plan de análisis, libro de Excel y **gráficos descriptivos** ([graficos/](04_analisis_estadistico/graficos/)) |
| [05_resultados](05_resultados/) | Tablas ([tablas/](05_resultados/tablas/)), **figuras finales** ([figuras/](05_resultados/figuras/)) e interpretación |
| [06_informe_final](06_informe_final/) | Informe final de los alumnos en Word y PDF |
| [07_referencias](07_referencias/) | Referencias y matriz bibliográfica |
| [scripts](scripts/) | Código reproducible (simulación, análisis, gráficos y actualización del informe) |

## Cómo reproducir el análisis

```bash
pip install -r requirements.txt
python scripts/01_simular_base_datos.py       # base simulada (semilla 2026)
python scripts/02_analisis_estadistico.py     # tablas, figuras finales y Excel de análisis
python scripts/02b_graficos_descriptivos.py   # gráficos descriptivos por variable
python scripts/03_actualizar_informe.py       # figuras del informe y exportación a PDF
```

Además, el flujo de **GitHub Actions** (`.github/workflows/analisis.yml`) ejecuta los scripts automáticamente
cada vez que se modifica el código o el informe, y guarda los resultados con el usuario Depor05.

## Estado del proyecto

Versión 1.2 – informe final de los alumnos incorporado (datos simulados).
