# 01. Protocolo de investigación

**Título:** Factores asociados al control glucémico inadecuado en pacientes con diabetes mellitus tipo 2 atendidos en
consultorio externo de un hospital público de Lima Metropolitana, 2026.

**Tipo de repositorio:** investigación científica / estadística médica.
**Línea de investigación:** enfermedades crónicas no transmisibles.

> Ejercicio académico: el protocolo es real en su diseño, pero la base de datos utilizada es simulada.

---

## 1. Planteamiento del problema

### 1.1 Descripción de la realidad problemática

La diabetes mellitus es una de las principales causas de morbilidad, discapacidad y mortalidad en el mundo. La
11.ª edición del Atlas de la Federación Internacional de Diabetes (IDF) estimó que en 2024 el 11,1 % de los adultos
de 20 a 79 años (589 millones de personas) vivía con diabetes, y proyecta 853 millones para 2050 [1]. En el Perú, el
mismo Atlas estima 1,3 millones de adultos con diabetes, con una prevalencia estandarizada por edad de 6,4 % [2].
El estudio poblacional PERUDIAB encontró una prevalencia de 7,0 % en adultos urbanos y de 8,4 % en Lima
Metropolitana [3], y la ENDES 2025 reportó que alrededor del 5 % de las personas de 15 años a más tiene un
diagnóstico médico de diabetes [4].

El control glucémico es el objetivo central del tratamiento porque reduce las complicaciones microvasculares y
macrovasculares. La Asociación Americana de Diabetes (ADA) recomienda, para la mayoría de adultos no gestantes,
una meta de hemoglobina glucosilada (HbA1c) menor de 7 % [5]. Sin embargo, en un hospital público de Lima cerca del
68 % de los pacientes ambulatorios no alcanzaba esta meta [6], y en una cohorte multicéntrica peruana solo el 58 %
la logró al año del diagnóstico [7]. A nivel de países de ingresos bajos y medianos, más de dos tercios de las
personas con diabetes tipo 2 presentan control inadecuado [8].

Entre los factores descritos destacan la no adherencia al tratamiento, la inactividad física, el tiempo de
enfermedad, el tipo de tratamiento y el nivel educativo [6,8,13]. Conocer cuáles de ellos están presentes en la
población atendida permite priorizar intervenciones de bajo costo en la consulta externa.

### 1.2 Formulación del problema

**Problema general**
¿Cuáles son los factores asociados al control glucémico inadecuado en pacientes con diabetes mellitus tipo 2
atendidos en consultorio externo de un hospital público de Lima Metropolitana, 2026?

**Problemas específicos**
1. ¿Cuál es la prevalencia de control glucémico inadecuado (HbA1c ≥ 7 %)?
2. ¿Cuáles son las características sociodemográficas y clínicas de los pacientes?
3. ¿Está asociada la no adherencia al tratamiento con el control glucémico inadecuado?
4. ¿Están asociados la inactividad física, el uso de insulina, el tiempo de enfermedad y el estado nutricional con
   el control glucémico inadecuado?

## 2. Objetivos

**Objetivo general:** determinar los factores asociados al control glucémico inadecuado en pacientes con diabetes
mellitus tipo 2 atendidos en consultorio externo de un hospital público de Lima Metropolitana, 2026.

**Objetivos específicos**
1. Estimar la prevalencia de control glucémico inadecuado.
2. Describir las características sociodemográficas y clínicas de la población de estudio.
3. Evaluar la asociación entre la adherencia al tratamiento y el control glucémico.
4. Evaluar la asociación de la actividad física, el tipo de tratamiento, el tiempo de enfermedad y el estado
   nutricional con el control glucémico.
5. Estimar razones de prevalencia ajustadas de los factores asociados.

## 3. Justificación

- **Teórica:** actualiza la evidencia local sobre los determinantes del control glucémico, en un contexto donde la
  prevalencia de diabetes sigue en aumento.
- **Práctica:** identifica factores modificables (adherencia, actividad física) sobre los que el equipo de salud
  puede intervenir en la consulta.
- **Metodológica:** documenta un análisis reproducible (código abierto, versiones fijadas) y aplica la regresión de
  Poisson con varianza robusta, recomendada para estimar razones de prevalencia en estudios transversales [11].
- **Social:** el mal control glucémico aumenta las complicaciones, la discapacidad y el gasto en salud de las familias.

## 4. Marco teórico (resumen)

- **Diabetes mellitus tipo 2:** enfermedad metabólica crónica caracterizada por hiperglucemia secundaria a
  resistencia a la insulina y deficiencia progresiva de su secreción.
- **HbA1c:** refleja el promedio de glucemia de los últimos 2 a 3 meses; la ADA recomienda medirla cada 3 meses en
  pacientes que no alcanzan sus metas [5].
- **Control glucémico adecuado:** HbA1c < 7 % en la mayoría de adultos no gestantes; metas menos estrictas pueden
  ser apropiadas en adultos mayores frágiles o con comorbilidad severa [5].
- **Adherencia terapéutica:** grado en que el paciente sigue las indicaciones de tratamiento; el test de
  Morisky-Green-Levine (4 ítems) es una herramienta breve y validada de autorreporte [10].
- **Actividad física:** la OMS recomienda al menos 150 minutos semanales de actividad aeróbica moderada [9].

## 5. Hipótesis

**Hipótesis general:** la no adherencia al tratamiento, la inactividad física y el uso de insulina están asociados
al control glucémico inadecuado en pacientes con diabetes mellitus tipo 2.

**Hipótesis estadísticas (para cada factor)**
- H0: la prevalencia de control inadecuado es igual en expuestos y no expuestos (RP = 1).
- H1: la prevalencia de control inadecuado es diferente en expuestos y no expuestos (RP ≠ 1).

## 6. Variables y operacionalización

| Variable | Tipo | Escala | Indicador | Categorías / unidad |
|---|---|---|---|---|
| Control glucémico (dependiente) | Cualitativa | Nominal | HbA1c | Adecuado < 7 % / Inadecuado ≥ 7 % |
| Adherencia | Cualitativa | Nominal | Test de Morisky-Green (4 ítems) | Adherente / No adherente |
| Actividad física | Cualitativa | Nominal | Minutos semanales de actividad moderada | Activo ≥ 150 / Inactivo < 150 |
| Tratamiento | Cualitativa | Nominal | Esquema en historia clínica | ADO / Insulina / ADO + insulina |
| Tiempo de enfermedad | Cuantitativa | Razón | Años desde el diagnóstico | Años (< 10 / ≥ 10) |
| Estado nutricional | Cualitativa | Ordinal | IMC (kg/m²) | Normal / Sobrepeso / Obesidad |
| Edad | Cuantitativa | Razón | Años cumplidos | Años (< 65 / ≥ 65) |
| Sexo | Cualitativa | Nominal | DNI | Femenino / Masculino |
| Grado de instrucción | Cualitativa | Ordinal | Autorreporte | Primaria / Secundaria / Superior |
| Estado civil | Cualitativa | Nominal | Autorreporte | Con pareja / Sin pareja |
| Hipertensión arterial | Cualitativa | Nominal | Diagnóstico en historia clínica | Sí / No |

El detalle de cada variable está en [02_instrumentos/diccionario_variables.csv](../02_instrumentos/diccionario_variables.csv).

## 7. Metodología

### 7.1 Tipo y diseño
Estudio cuantitativo, observacional, analítico, de corte transversal y prospectivo.

### 7.2 Población y muestra
- **Población:** pacientes adultos con DM2 atendidos en el consultorio externo de endocrinología durante 2026.
- **Tamaño de muestra:** fórmula para estimar una proporción:

  n = Z² · p · q / d² = (1,96² × 0,68 × 0,32) / 0,06² = 233 → con 10 % de pérdidas: **260 pacientes**

  (p = 0,68 según Huayanay-Espinoza et al. [6]; d = precisión de 6 %).
- **Muestreo:** probabilístico, aleatorio sistemático a partir de la agenda de citas.

### 7.3 Criterios de selección
**Inclusión:** edad ≥ 30 años; diagnóstico de DM2 de al menos un año; HbA1c registrada en los últimos 3 meses;
consentimiento informado firmado.
**Exclusión:** gestantes; enfermedad renal crónica estadio 4–5; anemia severa, hemoglobinopatías o transfusión
reciente (alteran la HbA1c); deterioro cognitivo que impida responder la entrevista.

### 7.4 Técnica e instrumento
Entrevista estructurada y revisión de la historia clínica, registradas en la ficha de recolección de datos
([02_instrumentos](../02_instrumentos/)), que incluye el test de Morisky-Green-Levine.

### 7.5 Procedimiento
1. Aprobación del comité de ética y autorización del hospital.
2. Capacitación de los encuestadores y prueba piloto de la ficha.
3. Selección de pacientes, consentimiento informado y aplicación de la ficha.
4. Revisión de la historia clínica (HbA1c, glucosa, tratamiento, comorbilidad).
5. Digitación doble de los datos, control de calidad y anonimización.

### 7.6 Plan de análisis estadístico
- **Descriptivo:** frecuencias absolutas y relativas; media y desviación estándar o mediana y rango intercuartílico
  según la prueba de Shapiro-Wilk.
- **Bivariado:** chi cuadrado de independencia (o exacta de Fisher); t de Student o U de Mann-Whitney.
- **Multivariado:** regresión de Poisson con varianza robusta para estimar razones de prevalencia (RP) crudas y
  ajustadas con IC 95 % [11].
- Nivel de significancia: p < 0,05. Software: Python 3 y Excel (ver [04_analisis_estadistico](../04_analisis_estadistico/)).

### 7.7 Aspectos éticos
Se respetarán los principios de la Declaración de Helsinki [12]: consentimiento informado, confidencialidad,
codificación anónima de los participantes y aprobación por un comité de ética. La base de datos publicada en este
repositorio es simulada y no contiene datos personales.

## 8. Cronograma (2026)

| Actividad | Mes 1 | Mes 2 | Mes 3 | Mes 4 |
|---|:-:|:-:|:-:|:-:|
| Elaboración y aprobación del protocolo | X | | | |
| Validación del instrumento y prueba piloto | X | X | | |
| Recolección de datos | | X | X | |
| Análisis estadístico | | | X | |
| Redacción del informe final | | | | X |

## 9. Presupuesto (referencial)

| Rubro | Costo (S/) |
|---|--:|
| Impresión de fichas y consentimientos | 150 |
| Movilidad y refrigerios | 300 |
| Materiales de escritorio | 100 |
| Imprevistos (10 %) | 55 |
| **Total** | **605** |

## 10. Referencias

Ver la lista completa y la matriz bibliográfica en [07_referencias](../07_referencias/).
