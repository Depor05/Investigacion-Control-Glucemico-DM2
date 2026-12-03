# 05. Resultados

> Archivo generado automáticamente por `scripts/02_analisis_estadistico.py`.
> **Datos simulados con fines educativos.** No corresponden a pacientes reales.

## Hallazgo principal

De los **260 pacientes** con diabetes mellitus tipo 2, **165 (63.5 %; IC 95 %: 57.5–69.1 %)**
presentaron **control glucémico inadecuado** (HbA1c ≥ 7 %). La HbA1c media fue
7.38 % (DE 1.25).

En el modelo de Poisson con varianza robusta, se asociaron de forma independiente al control inadecuado:

- **No adherencia al tratamiento** (test de Morisky-Green): RPa = 1.75; IC 95 %: 1.43–2.15.
- **Inactividad física**: RPa = 1.43; IC 95 %: 1.16–1.76.
- **Uso de insulina** (sola o combinada): RPa = 1.26; IC 95 %: 1.07–1.48.

El tiempo de enfermedad ≥ 10 años, el estado nutricional, la edad ≥ 65 años y el sexo no mostraron
asociación estadísticamente significativa tras el ajuste. El grado de instrucción primaria mostró una
asociación limítrofe (RPa = 1.24; IC 95 %: 1.00–1.53).

## Tabla 1. Variables numéricas (n = 260)

| Variable | Media | DE | Mediana | P25 | P75 | Mínimo | Máximo |
|---|---|---|---|---|---|---|---|
| Edad (años) | 60.85 | 11.48 | 61.0 | 53.0 | 68.0 | 30.0 | 88.0 |
| Tiempo de enfermedad (años) | 7.21 | 5.06 | 6.0 | 3.0 | 9.0 | 1.0 | 35.0 |
| IMC (kg/m²) | 28.7 | 4.82 | 28.6 | 25.28 | 31.92 | 18.5 | 42.9 |
| Glucosa en ayunas (mg/dL) | 164.77 | 41.93 | 164.0 | 133.0 | 191.25 | 70.0 | 302.0 |
| HbA1c (%) | 7.38 | 1.25 | 7.4 | 6.5 | 8.2 | 5.2 | 11.5 |

## Tabla 2. Características según control glucémico (prueba chi cuadrado)

| Variable | Categoría | n (%) adecuado | n (%) inadecuado | p |
|---|---|---|---|---|
| Sexo | Femenino | 48 (32.0 %) | 102 (68.0 %) | 0.076 |
|  | Masculino | 47 (42.7 %) | 63 (57.3 %) |  |
| Grupo de edad | < 65 años | 57 (35.6 %) | 103 (64.4 %) | 0.699 |
|  | >= 65 años | 38 (38.0 %) | 62 (62.0 %) |  |
| Grado de instrucción | Primaria | 16 (25.8 %) | 46 (74.2 %) | 0.091 |
|  | Secundaria | 43 (37.4 %) | 72 (62.6 %) |  |
|  | Superior | 36 (43.4 %) | 47 (56.6 %) |  |
| Estado civil | Con pareja | 63 (40.6 %) | 92 (59.4 %) | 0.095 |
|  | Sin pareja | 32 (30.5 %) | 73 (69.5 %) |  |
| Tiempo de enfermedad | < 10 años | 75 (38.3 %) | 121 (61.7 %) | 0.312 |
|  | >= 10 años | 20 (31.2 %) | 44 (68.8 %) |  |
| Estado nutricional (IMC) | Normal | 20 (33.9 %) | 39 (66.1 %) | 0.151 |
|  | Sobrepeso | 43 (43.9 %) | 55 (56.1 %) |  |
|  | Obesidad | 32 (31.1 %) | 71 (68.9 %) |  |
| Actividad física | Activo | 50 (51.5 %) | 47 (48.5 %) | < 0.001 |
|  | Inactivo | 45 (27.6 %) | 118 (72.4 %) |  |
| Tratamiento | ADO | 72 (43.6 %) | 93 (56.4 %) | 0.007 |
|  | Insulina | 7 (25.0 %) | 21 (75.0 %) |  |
|  | ADO + insulina | 16 (23.9 %) | 51 (76.1 %) |  |
| Hipertensión arterial | No | 69 (37.7 %) | 114 (62.3 %) | 0.547 |
|  | Sí | 26 (33.8 %) | 51 (66.2 %) |  |
| Adherencia (Morisky-Green) | Adherente | 67 (54.9 %) | 55 (45.1 %) | < 0.001 |
|  | No adherente | 28 (20.3 %) | 110 (79.7 %) |  |

## Tabla 3. Factores asociados al control glucémico inadecuado (Poisson con varianza robusta)

| Factor | RP cruda (IC 95 %) | p | RP ajustada (IC 95 %) | p  |
|---|---|---|---|---|
| No adherente (vs. adherente) | 1.77 (1.43–2.19) | < 0.001 | 1.75 (1.43–2.15) | < 0.001 |
| Tiempo de enfermedad >= 10 años | 1.11 (0.91–1.36) | 0.288 | 1.10 (0.92–1.32) | 0.305 |
| Inactividad física (vs. activo) | 1.49 (1.19–1.87) | 0.001 | 1.43 (1.16–1.76) | 0.001 |
| Uso de insulina (vs. solo ADO) | 1.34 (1.13–1.60) | 0.001 | 1.26 (1.07–1.48) | 0.005 |
| Estado nutricional (IMC): Sobrepeso (vs. normal) | 0.85 (0.66–1.09) | 0.205 | 1.02 (0.81–1.29) | 0.841 |
| Estado nutricional (IMC): Obesidad (vs. normal) | 1.04 (0.83–1.30) | 0.714 | 1.11 (0.91–1.36) | 0.297 |
| Edad >= 65 años | 0.96 (0.79–1.17) | 0.701 | 1.01 (0.85–1.21) | 0.899 |
| Sexo femenino (vs. masculino) | 1.19 (0.98–1.44) | 0.085 | 1.11 (0.92–1.32) | 0.271 |
| Grado de instrucción: Primaria (vs. superior) | 1.31 (1.03–1.66) | 0.027 | 1.24 (1.00–1.53) | 0.050 |
| Grado de instrucción: Secundaria (vs. superior) | 1.11 (0.87–1.40) | 0.403 | 1.03 (0.84–1.28) | 0.753 |

RP: razón de prevalencia; IC: intervalo de confianza. El modelo ajustado incluye todas las variables de la tabla.

## Figuras

![Figura 1](figuras/fig1_distribucion_hba1c.png)

![Figura 2](figuras/fig2_control_inadecuado_por_factor.png)

![Figura 3](figuras/fig3_hba1c_por_tratamiento.png)

![Figura 4](figuras/fig4_forest_rp_ajustadas.png)

![Figura 5](figuras/fig5_glucosa_vs_hba1c.png)

## Interpretación

1. Aproximadamente **dos de cada tres pacientes** no alcanzan la meta de HbA1c < 7 % recomendada por la ADA,
   cifra coherente con lo reportado en hospitales públicos de Lima y en países de ingresos medios.
2. La **no adherencia** es el factor de mayor magnitud: la prevalencia de control inadecuado es
   75 % mayor en
   los pacientes no adherentes, después de ajustar por las demás variables.
3. El **uso de insulina** probablemente refleja enfermedad más avanzada o intensificación tardía del
   tratamiento (confusión por indicación); no debe interpretarse como un efecto causal de la insulina.
4. La glucosa en ayunas se correlaciona fuertemente con la HbA1c (rho de Spearman = 0.85; p < 0.001).
5. Por ser un diseño transversal, las asociaciones no permiten establecer causalidad.

## Archivos de esta carpeta

| Archivo | Contenido |
|---|---|
| `tablas/tabla_frecuencias.csv` | Frecuencias absolutas y relativas |
| `tablas/tabla_descriptivos.csv` | Medidas de tendencia central y dispersión |
| `tablas/tabla_bivariado_categoricas.csv` | Tablas cruzadas y chi cuadrado |
| `tablas/tabla_bivariado_numericas.csv` | t de Student / U de Mann-Whitney |
| `tablas/tabla_razones_prevalencia.csv` | RP crudas y ajustadas |
| `figuras/*.png` | Figuras 1 a 5 |
| `resumen_resultados.json` | Resumen numérico usado para generar el informe final |
