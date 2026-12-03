# 03. Base de datos

> **Datos simulados.** La base se generó con `scripts/01_simular_base_datos.py` (semilla 2026) con fines
> exclusivamente educativos. No corresponde a pacientes reales.

## Archivos

| Archivo | Formato | Descripción |
|---|---|---|
| [base_dm2_simulada.xlsx](base_dm2_simulada.xlsx) | Excel | Base de datos de 260 pacientes (hoja "Base") |
| [base_dm2_simulada.csv](base_dm2_simulada.csv) | CSV (UTF-8) | Misma base en texto plano, para R, SPSS, Python o Excel |

## Estructura

- **260 filas** (una por paciente) y **19 columnas** (variables).
- Identificador anónimo: `DM2-001` a `DM2-260`.
- Sin valores perdidos.
- El significado, tipo y escala de cada variable está en el
  [diccionario de variables](../02_instrumentos/diccionario_variables.csv).

| Grupo | Variables |
|---|---|
| Sociodemográficas | edad, sexo, grado_instruccion, estado_civil |
| Clínicas | tiempo_enfermedad, imc, estado_nutricional, tratamiento, hipertension, actividad_fisica |
| Adherencia | mg1, mg2, mg3, mg4 (ítems de Morisky-Green), adherencia |
| Laboratorio | glucosa_ayunas, hba1c |
| Desenlace | control_glucemico (Adecuado / Inadecuado) |

## Control de calidad

El script de análisis verifica automáticamente: rangos plausibles de edad, IMC, HbA1c y glucosa; ausencia de
valores perdidos; identificadores únicos; y recalcula las variables derivadas (estado nutricional, adherencia y
control glucémico) a partir de los datos originales.
