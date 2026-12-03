# 04. Análisis estadístico

> Archivo generado automáticamente por los scripts del proyecto. **Datos simulados con fines educativos.**

## Contenido de la carpeta

| Archivo / carpeta | Contenido |
|---|---|
| [Analisis_estadistico_DM2.xlsx](Analisis_estadistico_DM2.xlsx) | Libro de Excel con tablas de frecuencias, descriptivos, pruebas de hipótesis, regresión y gráficos de Excel |
| [graficos/](graficos/) | 17 gráficos del análisis descriptivo (PNG) |

## Hojas del libro de Excel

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
5. **Análisis multivariado:** regresión de Poisson con varianza robusta para obtener razones de prevalencia (RP)
   crudas y ajustadas con IC 95 %. Se prefiere a la regresión logística porque el desenlace es frecuente y el
   odds ratio sobrestimaría la asociación (Barros y Hirakata, 2003).
6. **Visualización:** gráficos de barras, histogramas y diagramas de caja (esta carpeta); las figuras finales
   del estudio están en [05_resultados/figuras](../05_resultados/figuras/).

Nivel de significancia: α = 0,05.

## Gráficos del análisis descriptivo

### Frecuencias y porcentajes

**Control glucémico (HbA1c)**

![Control glucémico (HbA1c)](graficos/g01_control_glucemico.png)

**Sexo**

![Sexo](graficos/g02_sexo.png)

**Grupo de edad**

![Grupo de edad](graficos/g03_grupo_edad.png)

**Grado de instrucción**

![Grado de instrucción](graficos/g04_grado_instruccion.png)

**Estado civil**

![Estado civil](graficos/g05_estado_civil.png)

**Estado nutricional (IMC)**

![Estado nutricional (IMC)](graficos/g06_estado_nutricional.png)

**Actividad física**

![Actividad física](graficos/g07_actividad_fisica.png)

**Tratamiento**

![Tratamiento](graficos/g08_tratamiento.png)

**Hipertensión arterial**

![Hipertensión arterial](graficos/g09_hipertension.png)

**Adherencia (Morisky-Green)**

![Adherencia (Morisky-Green)](graficos/g10_adherencia.png)

### Distribución de variables numéricas

**Histograma de edad (años)**

![Histograma de edad (años)](graficos/g11_histograma_edad.png)

**Histograma de tiempo de enfermedad (años)**

![Histograma de tiempo de enfermedad (años)](graficos/g12_histograma_tiempo_enfermedad.png)

**Histograma de imc (kg/m²)**

![Histograma de imc (kg/m²)](graficos/g13_histograma_imc.png)

**Histograma de glucosa en ayunas (mg/dl)**

![Histograma de glucosa en ayunas (mg/dl)](graficos/g14_histograma_glucosa_ayunas.png)

**Histograma de hba1c (%)**

![Histograma de hba1c (%)](graficos/g15_histograma_hba1c.png)

### HbA1c según factores

**HbA1c según adherencia**

![HbA1c según adherencia](graficos/g16_hba1c_segun_adherencia.png)

**HbA1c según actividad física**

![HbA1c según actividad física](graficos/g17_hba1c_segun_actividad_fisica.png)

## Reproducir

```bash
python scripts/02_analisis_estadistico.py
python scripts/02b_graficos_descriptivos.py
```
