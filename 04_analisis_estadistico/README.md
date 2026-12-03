# 04. Análisis estadístico

## Libro de Excel

[Analisis_estadistico_DM2.xlsx](Analisis_estadistico_DM2.xlsx) contiene:

| Hoja | Contenido |
|---|---|
| Indice | Descripción del libro y resultado principal |
| Base | Base de datos recodificada (grupos de edad, tiempo de enfermedad, adherencia) |
| Frecuencias | Tablas de frecuencias absolutas y porcentajes |
| Descriptivos | Media, DE, mediana, percentiles, mínimo, máximo y prueba de Shapiro-Wilk |
| Bivariado | Tablas cruzadas con el control glucémico y prueba chi cuadrado |
| Numericas | Comparación de variables numéricas (t de Student / U de Mann-Whitney) |
| Regresion | Razones de prevalencia crudas y ajustadas (Poisson con varianza robusta) |
| Graficos | Tablas resumen con gráficos de barras de Excel |

## Plan de análisis

1. **Control de calidad** de la base (rangos, valores perdidos, duplicados).
2. **Estadística descriptiva:** frecuencias y porcentajes para variables cualitativas; media (DE) o mediana (RIC)
   para cuantitativas, según normalidad (Shapiro-Wilk).
3. **Prevalencia** de control glucémico inadecuado con IC 95 % (método de Wilson).
4. **Análisis bivariado:** chi cuadrado de independencia (exacta de Fisher si hay frecuencias esperadas < 5);
   t de Student (Welch) o U de Mann-Whitney para variables numéricas.
5. **Análisis multivariado:** regresión de Poisson con varianza robusta (estimador sándwich) para obtener razones de
   prevalencia (RP) crudas y ajustadas con IC 95 %. Se prefiere a la regresión logística porque el desenlace es
   frecuente (> 10 %) y el odds ratio sobrestimaría la asociación (Barros y Hirakata, 2003).
6. **Visualización:** histograma, gráfico de barras, diagrama de caja, forest plot y diagrama de dispersión.

Nivel de significancia: α = 0,05.

## Reproducir

```bash
python scripts/02_analisis_estadistico.py
```

El script genera este libro de Excel y todo el contenido de [05_resultados](../05_resultados/).
