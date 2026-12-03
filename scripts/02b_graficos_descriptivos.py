"""
02b_graficos_descriptivos.py
------------------------------------------------------------------
Genera los gráficos del análisis descriptivo (una figura por variable)
en 04_analisis_estadistico/graficos y actualiza el README de esa
carpeta con la galería de gráficos.

Uso (desde la raíz del repositorio, después de 01_simular_base_datos.py):
    python scripts/02b_graficos_descriptivos.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
BASE = RAIZ / "03_base_de_datos" / "base_dm2_simulada.csv"
DIR = RAIZ / "04_analisis_estadistico"
DIR_G = DIR / "graficos"
DIR_G.mkdir(parents=True, exist_ok=True)

AZUL, NARANJA = "#257de0", "#f47230"
TEXTO, TEXTO_2, GRILLA = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.edgecolor": TEXTO_2, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO_2, "ytick.color": TEXTO_2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRILLA, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "figure.dpi": 110, "savefig.dpi": 110,
    "savefig.bbox": "tight",
})

df = pd.read_csv(BASE)
N = len(df)
df["grupo_edad"] = np.where(df["edad"] >= 65, ">= 65 años", "< 65 años")
df["estado_nutricional"] = pd.cut(df["imc"], [0, 24.99, 29.99, 99],
                                  labels=["Normal", "Sobrepeso", "Obesidad"]).astype(str)
mg_ok = ((df["mg1"] == "No") & (df["mg2"] == "Sí") &
         (df["mg3"] == "No") & (df["mg4"] == "No"))
df["adherencia"] = np.where(mg_ok, "Adherente", "No adherente")
df["control_glucemico"] = np.where(df["hba1c"] >= 7.0, "Inadecuado", "Adecuado")

galeria = []   # (sección, archivo, título)


def guardar(fig, archivo, titulo, seccion):
    fig.savefig(DIR_G / archivo, facecolor="white")
    plt.close(fig)
    galeria.append((seccion, archivo, titulo))


# ------------------------------------------------------------------
# 1. Gráficos de barras: frecuencias y porcentajes
# ------------------------------------------------------------------
CATEGORICAS = [
    ("control_glucemico", "Control glucémico (HbA1c)", ["Adecuado", "Inadecuado"]),
    ("sexo", "Sexo", ["Femenino", "Masculino"]),
    ("grupo_edad", "Grupo de edad", ["< 65 años", ">= 65 años"]),
    ("grado_instruccion", "Grado de instrucción", ["Primaria", "Secundaria", "Superior"]),
    ("estado_civil", "Estado civil", ["Con pareja", "Sin pareja"]),
    ("estado_nutricional", "Estado nutricional (IMC)", ["Normal", "Sobrepeso", "Obesidad"]),
    ("actividad_fisica", "Actividad física", ["Activo", "Inactivo"]),
    ("tratamiento", "Tratamiento", ["ADO", "Insulina", "ADO + insulina"]),
    ("hipertension", "Hipertensión arterial", ["No", "Sí"]),
    ("adherencia", "Adherencia (Morisky-Green)", ["Adherente", "No adherente"]),
]

for k, (var, titulo, orden) in enumerate(CATEGORICAS, start=1):
    conteo = df[var].value_counts().reindex(orden, fill_value=0)
    pct = 100 * conteo / N
    fig, ax = plt.subplots(figsize=(6.4, 0.9 + 0.62 * len(orden)))
    ypos = np.arange(len(orden))[::-1]
    colores = ([AZUL, NARANJA] if var == "control_glucemico" else [AZUL] * len(orden))
    ax.barh(ypos, conteo.values, color=colores, height=0.6, edgecolor="white", linewidth=2)
    for yy, n, p in zip(ypos, conteo.values, pct.values):
        ax.text(n + N * 0.01, yy, f"{n} ({p:.1f} %)", va="center", color=TEXTO, fontsize=9)
    ax.set_yticks(ypos, orden)
    ax.set_xlim(0, max(conteo.values) * 1.28)
    ax.set_xlabel("Número de pacientes")
    ax.set_title(f"{titulo} (n = {N})", loc="left", color=TEXTO)
    ax.grid(axis="y", visible=False)
    guardar(fig, f"g{k:02d}_{var}.png", titulo, "Frecuencias y porcentajes")

# ------------------------------------------------------------------
# 2. Histogramas de variables numéricas
# ------------------------------------------------------------------
NUMERICAS = [
    ("edad", "Edad (años)", 5),
    ("tiempo_enfermedad", "Tiempo de enfermedad (años)", 2),
    ("imc", "IMC (kg/m²)", 2),
    ("glucosa_ayunas", "Glucosa en ayunas (mg/dL)", 20),
    ("hba1c", "HbA1c (%)", 0.5),
]
k = len(CATEGORICAS)
for var, titulo, ancho in NUMERICAS:
    k += 1
    x = df[var]
    bins = np.arange(np.floor(x.min() / ancho) * ancho, x.max() + ancho, ancho)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    alturas, _, _ = ax.hist(x, bins=bins, color=AZUL, edgecolor="white", linewidth=2)
    ax.set_ylim(0, alturas.max() * 1.32)   # espacio para la leyenda
    ax.axvline(x.mean(), color=TEXTO, linestyle="--", linewidth=1.2,
               label=f"Media = {x.mean():.1f} (DE {x.std():.1f})")
    ax.axvline(x.median(), color=NARANJA, linestyle=":", linewidth=1.8,
               label=f"Mediana = {x.median():.1f}")
    ax.legend(frameon=False, loc="upper right", fontsize=8.5)
    ax.set_xlabel(titulo); ax.set_ylabel("Número de pacientes")
    ax.set_title(f"Histograma: {titulo}", loc="left", color=TEXTO)
    ax.grid(axis="x", visible=False)
    guardar(fig, f"g{k:02d}_histograma_{var}.png", f"Histograma de {titulo.lower()}",
            "Distribución de variables numéricas")

# ------------------------------------------------------------------
# 3. HbA1c según factores (diagramas de caja)
# ------------------------------------------------------------------
for var, titulo, orden in [("adherencia", "Adherencia", ["Adherente", "No adherente"]),
                           ("actividad_fisica", "Actividad física", ["Activo", "Inactivo"])]:
    k += 1
    grupos = [df.loc[df[var] == c, "hba1c"] for c in orden]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    bp = ax.boxplot(grupos, patch_artist=True, widths=0.5,
                    medianprops={"color": TEXTO, "linewidth": 2},
                    flierprops={"marker": "o", "markersize": 4,
                                "markerfacecolor": TEXTO_2, "markeredgecolor": "white"})
    for caja, col in zip(bp["boxes"], [AZUL, NARANJA]):
        caja.set(facecolor=col, alpha=0.85, edgecolor="white", linewidth=1.5)
    ax.set_xticks(range(1, len(orden) + 1), [f"{c}\n(n = {len(g)})" for c, g in zip(orden, grupos)])
    ax.axhline(7, color=TEXTO, linestyle="--", linewidth=1.2)
    ax.text(1.5, 7.08, "Meta < 7 %", fontsize=8.5, color=TEXTO, ha="center")
    ax.set_ylabel("HbA1c (%)")
    ax.set_title(f"HbA1c según {titulo.lower()}", loc="left", color=TEXTO)
    ax.grid(axis="x", visible=False)
    guardar(fig, f"g{k:02d}_hba1c_segun_{var}.png", f"HbA1c según {titulo.lower()}",
            "HbA1c según factores")

# ------------------------------------------------------------------
# 4. README de la carpeta con la galería
# ------------------------------------------------------------------
secciones = {}
for sec, archivo, titulo in galeria:
    secciones.setdefault(sec, []).append((archivo, titulo))

bloques = []
for sec, items in secciones.items():
    bloques.append(f"### {sec}\n")
    for archivo, titulo in items:
        bloques.append(f"**{titulo}**\n\n![{titulo}](graficos/{archivo})\n")
galeria_md = "\n".join(bloques)

readme = f"""# 04. Análisis estadístico

> Archivo generado automáticamente por los scripts del proyecto. **Datos simulados con fines educativos.**

## Contenido de la carpeta

| Archivo / carpeta | Contenido |
|---|---|
| [Analisis_estadistico_DM2.xlsx](Analisis_estadistico_DM2.xlsx) | Libro de Excel con tablas de frecuencias, descriptivos, pruebas de hipótesis, regresión y gráficos de Excel |
| [graficos/](graficos/) | {len(galeria)} gráficos del análisis descriptivo (PNG) |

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

{galeria_md}
## Reproducir

```bash
python scripts/02_analisis_estadistico.py
python scripts/02b_graficos_descriptivos.py
```
"""
(DIR / "README.md").write_text(readme, encoding="utf-8")
print(f"{len(galeria)} gráficos generados en 04_analisis_estadistico/graficos")
