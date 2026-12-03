"""
02_analisis_estadistico.py
------------------------------------------------------------------
Análisis estadístico reproducible del estudio sobre control glucémico
en diabetes mellitus tipo 2 (datos simulados con fines educativos).

Etapas:
  1. Lectura y control de calidad de la base.
  2. Análisis descriptivo (frecuencias, medidas de tendencia central
     y dispersión).
  3. Análisis bivariado (chi cuadrado, t de Student / U de Mann-Whitney).
  4. Análisis multivariado: regresión de Poisson con varianza robusta
     (razones de prevalencia crudas y ajustadas, IC 95 %).
  5. Gráficos (PNG) y libro de Excel con tablas y gráficos nativos.

Uso (desde la raíz del repositorio):
    python scripts/02_analisis_estadistico.py

Requiere: pandas, numpy, scipy, matplotlib, openpyxl
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from scipy import stats
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

RAIZ = Path(__file__).resolve().parents[1]
BASE = RAIZ / "03_base_de_datos" / "base_dm2_simulada.csv"
DIR_ANALISIS = RAIZ / "04_analisis_estadistico"
DIR_RES = RAIZ / "05_resultados"
DIR_FIG = DIR_RES / "figuras"
DIR_TAB = DIR_RES / "tablas"
for d in (DIR_ANALISIS, DIR_FIG, DIR_TAB):
    d.mkdir(parents=True, exist_ok=True)

# Paleta (slots categóricos 1 y 2 de la paleta de referencia) y tintas de texto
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

# ------------------------------------------------------------------
# 1. Lectura y control de calidad
# ------------------------------------------------------------------
df = pd.read_csv(BASE)
controles = {
    "Edad entre 18 y 100 años": df["edad"].between(18, 100).all(),
    "IMC entre 15 y 60 kg/m2": df["imc"].between(15, 60).all(),
    "HbA1c entre 4 y 18 %": df["hba1c"].between(4, 18).all(),
    "Glucosa entre 40 y 600 mg/dL": df["glucosa_ayunas"].between(40, 600).all(),
    "Sin valores perdidos": not df.isna().any().any(),
    "Identificadores únicos": df["id"].is_unique,
}
for k, v in controles.items():
    print(f"[{'OK' if v else 'REVISAR'}] {k}")

# Recodificación de variables (se recalculan para garantizar consistencia)
df["estado_nutricional"] = pd.cut(df["imc"], [0, 24.99, 29.99, 99],
                                  labels=["Normal", "Sobrepeso", "Obesidad"])
mg_ok = ((df["mg1"] == "No") & (df["mg2"] == "Sí") &
         (df["mg3"] == "No") & (df["mg4"] == "No"))
df["adherencia"] = np.where(mg_ok, "Adherente", "No adherente")
df["control_glucemico"] = np.where(df["hba1c"] >= 7.0, "Inadecuado", "Adecuado")
df["y"] = (df["control_glucemico"] == "Inadecuado").astype(int)
df["grupo_edad"] = np.where(df["edad"] >= 65, ">= 65 años", "< 65 años")
df["tiempo_cat"] = np.where(df["tiempo_enfermedad"] >= 10, ">= 10 años", "< 10 años")
df["usa_insulina"] = np.where(df["tratamiento"] == "ADO", "No (solo ADO)", "Sí")

ORDEN = {
    "sexo": ["Femenino", "Masculino"],
    "grupo_edad": ["< 65 años", ">= 65 años"],
    "grado_instruccion": ["Primaria", "Secundaria", "Superior"],
    "estado_civil": ["Con pareja", "Sin pareja"],
    "tiempo_cat": ["< 10 años", ">= 10 años"],
    "estado_nutricional": ["Normal", "Sobrepeso", "Obesidad"],
    "actividad_fisica": ["Activo", "Inactivo"],
    "tratamiento": ["ADO", "Insulina", "ADO + insulina"],
    "hipertension": ["No", "Sí"],
    "adherencia": ["Adherente", "No adherente"],
    "control_glucemico": ["Adecuado", "Inadecuado"],
}
ETIQUETA = {
    "sexo": "Sexo", "grupo_edad": "Grupo de edad",
    "grado_instruccion": "Grado de instrucción", "estado_civil": "Estado civil",
    "tiempo_cat": "Tiempo de enfermedad", "estado_nutricional": "Estado nutricional (IMC)",
    "actividad_fisica": "Actividad física", "tratamiento": "Tratamiento",
    "hipertension": "Hipertensión arterial", "adherencia": "Adherencia (Morisky-Green)",
    "control_glucemico": "Control glucémico (HbA1c)",
}
NUMERICAS = {"edad": "Edad (años)", "tiempo_enfermedad": "Tiempo de enfermedad (años)",
             "imc": "IMC (kg/m²)", "glucosa_ayunas": "Glucosa en ayunas (mg/dL)",
             "hba1c": "HbA1c (%)"}

# ------------------------------------------------------------------
# 2. Análisis descriptivo
# ------------------------------------------------------------------
filas = []
for var, cats in ORDEN.items():
    conteo = df[var].value_counts()
    for c in cats:
        n = int(conteo.get(c, 0))
        filas.append({"Variable": ETIQUETA[var], "Categoría": c,
                      "n": n, "%": round(100 * n / len(df), 1)})
frecuencias = pd.DataFrame(filas)

desc = []
for var, etq in NUMERICAS.items():
    x = df[var]
    sw = stats.shapiro(x)
    desc.append({"Variable": etq, "n": int(x.count()), "Media": round(x.mean(), 2),
                 "DE": round(x.std(), 2), "Mediana": round(x.median(), 2),
                 "P25": round(x.quantile(.25), 2), "P75": round(x.quantile(.75), 2),
                 "Mínimo": round(x.min(), 2), "Máximo": round(x.max(), 2),
                 "Shapiro-Wilk p": round(sw.pvalue, 4)})
descriptivos = pd.DataFrame(desc)

# Prevalencia de control inadecuado con IC 95 % (Wilson)
n_inad, n_tot = int(df["y"].sum()), len(df)
p_hat = n_inad / n_tot
z = 1.959964
den = 1 + z**2 / n_tot
centro = (p_hat + z**2 / (2 * n_tot)) / den
semi = z * np.sqrt(p_hat * (1 - p_hat) / n_tot + z**2 / (4 * n_tot**2)) / den
prev = {"n": n_inad, "N": n_tot, "p": 100 * p_hat,
        "li": 100 * (centro - semi), "ls": 100 * (centro + semi)}

# ------------------------------------------------------------------
# 3. Análisis bivariado
# ------------------------------------------------------------------
def fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"

biv = []
for var in [v for v in ORDEN if v != "control_glucemico"]:
    tabla = pd.crosstab(df[var], df["control_glucemico"]).reindex(ORDEN[var])
    chi2, p, gl, esperado = stats.chi2_contingency(tabla, correction=False)
    prueba = "Chi cuadrado"
    if (esperado < 5).any() and tabla.shape == (2, 2):
        p = stats.fisher_exact(tabla.values)[1]
        prueba = "Exacta de Fisher"
    for c in ORDEN[var]:
        a = int(tabla.loc[c, "Adecuado"]); i = int(tabla.loc[c, "Inadecuado"])
        biv.append({"Variable": ETIQUETA[var], "Categoría": c,
                    "Adecuado n": a, "Adecuado %": round(100 * a / (a + i), 1),
                    "Inadecuado n": i, "Inadecuado %": round(100 * i / (a + i), 1),
                    "Prueba": prueba, "Estadístico": round(chi2, 2), "gl": gl,
                    "p": round(p, 4)})
bivariado_cat = pd.DataFrame(biv)

biv_num = []
for var, etq in NUMERICAS.items():
    if var in ("hba1c", "glucosa_ayunas"):
        continue  # definen el desenlace
    g0 = df.loc[df.y == 0, var]; g1 = df.loc[df.y == 1, var]
    normal = stats.shapiro(df[var]).pvalue >= 0.05
    if normal:
        est, p = stats.ttest_ind(g1, g0, equal_var=False)
        prueba, r0, r1 = ("t de Student (Welch)", f"{g0.mean():.1f} ± {g0.std():.1f}",
                          f"{g1.mean():.1f} ± {g1.std():.1f}")
    else:
        est, p = stats.mannwhitneyu(g1, g0)
        prueba = "U de Mann-Whitney"
        r0 = f"{g0.median():.1f} ({g0.quantile(.25):.1f}–{g0.quantile(.75):.1f})"
        r1 = f"{g1.median():.1f} ({g1.quantile(.25):.1f}–{g1.quantile(.75):.1f})"
    biv_num.append({"Variable": etq, "Adecuado": r0, "Inadecuado": r1,
                    "Prueba": prueba, "Estadístico": round(float(est), 2),
                    "p": round(float(p), 4)})
bivariado_num = pd.DataFrame(biv_num)

# ------------------------------------------------------------------
# 4. Regresión de Poisson con varianza robusta (sandwich, HC0)
# ------------------------------------------------------------------
def poisson_robusta(X, y, iter_max=100, tol=1e-10):
    """Ajusta log(E[y]) = X·b por IRLS y devuelve b y su varianza robusta."""
    b = np.zeros(X.shape[1])
    b[0] = np.log(y.mean())
    for _ in range(iter_max):
        mu = np.exp(X @ b)
        W = X.T @ (X * mu[:, None])
        paso = np.linalg.solve(W, X.T @ (y - mu))
        b += paso
        if np.max(np.abs(paso)) < tol:
            break
    mu = np.exp(X @ b)
    pan = np.linalg.inv(X.T @ (X * mu[:, None]))
    carne = X.T @ (X * ((y - mu) ** 2)[:, None])
    return b, pan @ carne @ pan

FACTORES = [  # (variable, categoría de referencia, etiqueta en tablas)
    ("adherencia", "Adherente", "No adherente (vs. adherente)"),
    ("tiempo_cat", "< 10 años", "Tiempo de enfermedad >= 10 años"),
    ("actividad_fisica", "Activo", "Inactividad física (vs. activo)"),
    ("usa_insulina", "No (solo ADO)", "Uso de insulina (vs. solo ADO)"),
    ("estado_nutricional", "Normal", None),
    ("grupo_edad", "< 65 años", "Edad >= 65 años"),
    ("sexo", "Masculino", "Sexo femenino (vs. masculino)"),
    ("grado_instruccion", "Superior", None),
]

def matriz(factores):
    cols, nombres = [np.ones(len(df))], ["Intercepto"]
    for var, ref, etq in factores:
        niveles = [c for c in pd.unique(df[var]) if c != ref]
        if var in ORDEN:
            niveles = [c for c in ORDEN[var] if c != ref]
        for c in niveles:
            cols.append((df[var] == c).astype(float).values)
            nombres.append(etq if etq and len(niveles) == 1 else
                           f"{ETIQUETA.get(var, var)}: {c} (vs. {ref.lower()})")
    return np.column_stack(cols), nombres

def tabla_rp(b, V, nombres):
    ee = np.sqrt(np.diag(V))
    zval = b / ee
    p = 2 * stats.norm.sf(np.abs(zval))
    return pd.DataFrame({"Término": nombres, "RP": np.exp(b),
                         "IC95% inferior": np.exp(b - z * ee),
                         "IC95% superior": np.exp(b + z * ee), "p": p}).iloc[1:]

y = df["y"].values.astype(float)
crudas = []
for f in FACTORES:
    X, nombres = matriz([f])
    b, V = poisson_robusta(X, y)
    crudas.append(tabla_rp(b, V, nombres))
rp_crudas = pd.concat(crudas, ignore_index=True)

X, nombres = matriz(FACTORES)
b, V = poisson_robusta(X, y)
rp_ajustadas = tabla_rp(b, V, nombres).reset_index(drop=True)

rp = rp_crudas.merge(rp_ajustadas, on="Término", suffixes=(" crudo", " ajustado"))
for c in rp.columns[1:]:
    rp[c] = rp[c].astype(float).round(3 if c.startswith("p") else 2)

# ------------------------------------------------------------------
# 5. Gráficos
# ------------------------------------------------------------------
def guardar(fig, nombre):
    fig.savefig(DIR_FIG / nombre, facecolor="white")
    plt.close(fig)

# Figura 1. Distribución de HbA1c
fig, ax = plt.subplots(figsize=(7, 4))
bins = np.arange(5.0, 12.01, 0.5)
ax.hist(df.loc[df.hba1c < 7, "hba1c"], bins=bins, color=AZUL,
        edgecolor="white", linewidth=2, label="Adecuado (< 7 %)")
ax.hist(df.loc[df.hba1c >= 7, "hba1c"], bins=bins, color=NARANJA,
        edgecolor="white", linewidth=2, label="Inadecuado (≥ 7 %)")
ax.axvline(7, color=TEXTO, linestyle="--", linewidth=1.2)
ax.text(6.92, ax.get_ylim()[1] * 0.95, "Meta ADA: HbA1c < 7 %", color=TEXTO,
        fontsize=9, ha="right")
ax.set_xlabel("HbA1c (%)"); ax.set_ylabel("Número de pacientes")
ax.set_title("Figura 1. Distribución de la HbA1c (n = 260)", loc="left", color=TEXTO)
ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(1, 0.88))
ax.grid(axis="x", visible=False)
guardar(fig, "fig1_distribucion_hba1c.png")

# Figura 2. Control inadecuado (%) según factores
pares = [("adherencia", "Adherencia"), ("actividad_fisica", "Actividad física"),
         ("usa_insulina", "Uso de insulina"), ("tiempo_cat", "Tiempo de enfermedad")]
etiquetas, valores = [], []
for var, nom in pares:
    for c in ORDEN.get(var, ["No (solo ADO)", "Sí"]):
        sub = df[df[var] == c]
        etiquetas.append(f"{nom}: {c}")
        valores.append(100 * sub.y.mean())
fig, ax = plt.subplots(figsize=(7.5, 4.6))
ypos = np.arange(len(etiquetas))[::-1]
colores = [AZUL if i % 2 == 0 else NARANJA for i in range(len(etiquetas))]
ax.barh(ypos, valores, color=colores, height=0.62, edgecolor="white", linewidth=2)
for yy, v in zip(ypos, valores):
    ax.text(v + 1, yy, f"{v:.1f} %", va="center", color=TEXTO, fontsize=9)
ax.set_yticks(ypos, etiquetas)
ax.set_xlim(0, 100); ax.set_xlabel("Pacientes con control glucémico inadecuado (%)")
ax.set_title("Figura 2. Control inadecuado según factores de interés", loc="left", color=TEXTO)
ax.grid(axis="y", visible=False)
guardar(fig, "fig2_control_inadecuado_por_factor.png")

# Figura 3. HbA1c según tratamiento (diagrama de caja)
fig, ax = plt.subplots(figsize=(7, 4))
grupos = [df.loc[df.tratamiento == t, "hba1c"] for t in ORDEN["tratamiento"]]
bp = ax.boxplot(grupos, patch_artist=True, widths=0.5,
                medianprops={"color": TEXTO, "linewidth": 2},
                flierprops={"marker": "o", "markersize": 4,
                            "markerfacecolor": TEXTO_2, "markeredgecolor": "white"})
for caja in bp["boxes"]:
    caja.set(facecolor=AZUL, alpha=0.85, edgecolor="white", linewidth=1.5)
ax.set_xticks([1, 2, 3], [f"{t}\n(n = {len(g)})" for t, g in zip(ORDEN["tratamiento"], grupos)])
ax.axhline(7, color=TEXTO, linestyle="--", linewidth=1.2)
ax.set_ylabel("HbA1c (%)")
ax.set_title("Figura 3. HbA1c según esquema de tratamiento", loc="left", color=TEXTO)
ax.grid(axis="x", visible=False)
guardar(fig, "fig3_hba1c_por_tratamiento.png")

# Figura 4. Forest plot de RP ajustadas
fig, ax = plt.subplots(figsize=(8, 4.8))
fp = rp_ajustadas.iloc[::-1].reset_index(drop=True)
for i, r in fp.iterrows():
    sig = r["p"] < 0.05
    col = NARANJA if sig else TEXTO_2
    ax.plot([r["IC95% inferior"], r["IC95% superior"]], [i, i], color=col, linewidth=2)
    ax.plot(r["RP"], i, "o", color=col, markersize=8, markeredgecolor="white")
    ax.text(2.45, i, f"{r['RP']:.2f} ({r['IC95% inferior']:.2f}–{r['IC95% superior']:.2f})",
            va="center", fontsize=8.5, color=TEXTO)
ax.axvline(1, color=TEXTO, linewidth=1)
ax.set_yticks(range(len(fp)), fp["Término"])
ax.set_xlim(0.4, 2.4); ax.set_xscale("log")
ax.set_xticks([0.5, 0.75, 1, 1.5, 2], ["0.5", "0.75", "1", "1.5", "2"])
ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.set_xlabel("Razón de prevalencia ajustada (IC 95 %, escala log)")
ax.set_title("Figura 4. Factores asociados al control inadecuado (Poisson robusta)",
             loc="left", color=TEXTO)
ax.grid(axis="y", visible=False)
ax.text(2.45, len(fp) - 0.35, "RPa (IC 95 %)", fontsize=8.5, color=TEXTO_2, fontweight="bold")
guardar(fig, "fig4_forest_rp_ajustadas.png")

# Figura 5. Glucosa en ayunas vs HbA1c
r_s, p_s = stats.spearmanr(df["hba1c"], df["glucosa_ayunas"])
fig, ax = plt.subplots(figsize=(7, 4.2))
for lab, col in (("Adecuado", AZUL), ("Inadecuado", NARANJA)):
    s = df[df.control_glucemico == lab]
    ax.scatter(s["hba1c"], s["glucosa_ayunas"], s=26, color=col, alpha=0.85,
               edgecolor="white", linewidth=0.8, label=lab)
pend, inter = np.polyfit(df["hba1c"], df["glucosa_ayunas"], 1)
xx = np.linspace(df.hba1c.min(), df.hba1c.max(), 50)
ax.plot(xx, inter + pend * xx, color=TEXTO, linewidth=1.5)
ax.set_xlabel("HbA1c (%)"); ax.set_ylabel("Glucosa en ayunas (mg/dL)")
ax.set_title(f"Figura 5. Glucosa en ayunas y HbA1c (rho de Spearman = {r_s:.2f})",
             loc="left", color=TEXTO)
ax.legend(frameon=False, title="Control glucémico")
guardar(fig, "fig5_glucosa_vs_hba1c.png")

# ------------------------------------------------------------------
# 6. Exportar tablas (CSV) y libro de Excel con gráficos nativos
# ------------------------------------------------------------------
frecuencias.to_csv(DIR_TAB / "tabla_frecuencias.csv", index=False, encoding="utf-8-sig")
descriptivos.to_csv(DIR_TAB / "tabla_descriptivos.csv", index=False, encoding="utf-8-sig")
bivariado_cat.to_csv(DIR_TAB / "tabla_bivariado_categoricas.csv", index=False, encoding="utf-8-sig")
bivariado_num.to_csv(DIR_TAB / "tabla_bivariado_numericas.csv", index=False, encoding="utf-8-sig")
rp.to_csv(DIR_TAB / "tabla_razones_prevalencia.csv", index=False, encoding="utf-8-sig")

xlsx = DIR_ANALISIS / "Analisis_estadistico_DM2.xlsx"
cols_base = ["id", "edad", "grupo_edad", "sexo", "grado_instruccion", "estado_civil",
             "tiempo_enfermedad", "tiempo_cat", "imc", "estado_nutricional",
             "actividad_fisica", "tratamiento", "hipertension", "mg1", "mg2", "mg3",
             "mg4", "adherencia", "glucosa_ayunas", "hba1c", "control_glucemico"]
with pd.ExcelWriter(xlsx, engine="openpyxl") as xw:
    pd.DataFrame({"Contenido": [
        "Análisis estadístico – Control glucémico en DM2 (DATOS SIMULADOS, uso educativo)",
        "Hoja Base: base de datos recodificada (n = 260).",
        "Hoja Frecuencias: frecuencias absolutas y porcentajes de variables categóricas.",
        "Hoja Descriptivos: medidas de tendencia central, dispersión y normalidad.",
        "Hoja Bivariado: tablas cruzadas con el control glucémico y pruebas de hipótesis.",
        "Hoja Numericas: comparación de variables numéricas según control glucémico.",
        "Hoja Regresion: razones de prevalencia crudas y ajustadas (Poisson robusta).",
        "Hoja Graficos: tablas resumen con gráficos de barras nativos de Excel.",
        f"Prevalencia de control inadecuado: {prev['p']:.1f} % (IC 95 %: {prev['li']:.1f}–{prev['ls']:.1f}).",
        "Generado con scripts/02_analisis_estadistico.py",
    ]}).to_excel(xw, sheet_name="Indice", index=False)
    df[cols_base].to_excel(xw, sheet_name="Base", index=False)
    frecuencias.to_excel(xw, sheet_name="Frecuencias", index=False)
    descriptivos.to_excel(xw, sheet_name="Descriptivos", index=False)
    bivariado_cat.to_excel(xw, sheet_name="Bivariado", index=False)
    bivariado_num.to_excel(xw, sheet_name="Numericas", index=False)
    rp.to_excel(xw, sheet_name="Regresion", index=False)

    # Hoja de gráficos: % de control inadecuado por factor
    resumen = []
    for var, nom in pares + [("tratamiento", "Tratamiento"), ("estado_nutricional", "Estado nutricional")]:
        for c in ORDEN.get(var, ["No (solo ADO)", "Sí"]):
            sub = df[df[var] == c]
            resumen.append({"Grupo": f"{nom}: {c}", "n": len(sub),
                            "% control adecuado": round(100 * (1 - sub.y.mean()), 1),
                            "% control inadecuado": round(100 * sub.y.mean(), 1)})
    pd.DataFrame(resumen).to_excel(xw, sheet_name="Graficos", index=False)
    pd.DataFrame({"Control glucémico": ["Adecuado", "Inadecuado"],
                  "n": [n_tot - n_inad, n_inad],
                  "%": [round(100 - prev["p"], 1), round(prev["p"], 1)]}
                 ).to_excel(xw, sheet_name="Graficos", index=False, startcol=6)

wb = load_workbook(xlsx)
cab = PatternFill("solid", fgColor="1F4E79")
borde = Border(bottom=Side(style="thin", color="BFBFBF"))
for ws in wb.worksheets:
    for celda in ws[1]:
        if celda.value is not None:
            celda.font = Font(bold=True, color="FFFFFF")
            celda.fill = cab
            celda.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for col in ws.columns:
        ancho = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(max(ancho + 2, 9), 48)
    ws.freeze_panes = "A2"
wb["Indice"].column_dimensions["A"].width = 95

ws = wb["Graficos"]
n_filas = len(resumen) + 1
g1 = BarChart(); g1.type = "bar"; g1.grouping = "stacked"; g1.overlap = 100
g1.title = "Control glucémico según factores (%)"
g1.y_axis.title = "%"; g1.y_axis.scaling.max = 100
g1.add_data(Reference(ws, min_col=3, max_col=4, min_row=1, max_row=n_filas), titles_from_data=True)
g1.set_categories(Reference(ws, min_col=1, min_row=2, max_row=n_filas))
g1.height, g1.width = 11, 20
g1.series[0].graphicalProperties.solidFill = AZUL[1:]
g1.series[1].graphicalProperties.solidFill = NARANJA[1:]
ws.add_chart(g1, "K2")
g2 = BarChart(); g2.title = "Control glucémico (n = 260)"; g2.y_axis.title = "Pacientes"
g2.add_data(Reference(ws, min_col=8, min_row=1, max_row=3), titles_from_data=True)
g2.set_categories(Reference(ws, min_col=7, min_row=2, max_row=3))
g2.series[0].graphicalProperties.solidFill = AZUL[1:]
g2.legend = None; g2.height, g2.width = 8, 12
ws.add_chart(g2, "K25")
wb.save(xlsx)

# ------------------------------------------------------------------
# 7. Resumen en JSON (lo usa el script del informe)
# ------------------------------------------------------------------
def num(v):
    return float(v) if isinstance(v, (np.floating, float, int, np.integer)) else v

resumen_json = {
    "n": n_tot, "prevalencia": prev,
    "descriptivos": descriptivos.to_dict(orient="records"),
    "frecuencias": frecuencias.to_dict(orient="records"),
    "bivariado_cat": bivariado_cat.to_dict(orient="records"),
    "bivariado_num": bivariado_num.to_dict(orient="records"),
    "rp": rp.to_dict(orient="records"),
    "spearman": {"rho": float(r_s), "p": float(p_s)},
    "controles_calidad": {k: bool(v) for k, v in controles.items()},
}
(DIR_RES / "resumen_resultados.json").write_text(
    json.dumps(resumen_json, ensure_ascii=False, indent=2, default=num), encoding="utf-8")

print(f"\nPrevalencia de control inadecuado: {prev['p']:.1f} % "
      f"(IC 95 %: {prev['li']:.1f}–{prev['ls']:.1f})")
print("\nRazones de prevalencia:")
print(rp.to_string(index=False))
print("\nComparación de numéricas:")
print(bivariado_num.to_string(index=False))

# ------------------------------------------------------------------
# 8. Copia de la base en Excel (03_base_de_datos) y README de resultados
# ------------------------------------------------------------------
base_xlsx = RAIZ / "03_base_de_datos" / "base_dm2_simulada.xlsx"
with pd.ExcelWriter(base_xlsx, engine="openpyxl") as xw:
    pd.read_csv(BASE).to_excel(xw, sheet_name="Base", index=False)
wb = load_workbook(base_xlsx)
ws = wb["Base"]
for celda in ws[1]:
    celda.font = Font(bold=True, color="FFFFFF"); celda.fill = cab
for col in ws.columns:
    ancho = max(len(str(c.value)) if c.value is not None else 0 for c in col)
    ws.column_dimensions[col[0].column_letter].width = min(max(ancho + 2, 8), 22)
ws.freeze_panes = "B2"
wb.save(base_xlsx)


def md_tabla(dfm):
    cab_md = "| " + " | ".join(map(str, dfm.columns)) + " |"
    sep = "|" + "|".join(["---"] * len(dfm.columns)) + "|"
    cuerpo = ["| " + " | ".join(map(str, r)) + " |" for r in dfm.itertuples(index=False)]
    return "\n".join([cab_md, sep, *cuerpo])


def p_txt(p):
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


t2 = bivariado_cat.copy()
pv = t2.groupby("Variable", sort=False)["p"].first()
t2["n (%) inadecuado"] = [f"{a} ({b:.1f} %)" for a, b in zip(t2["Inadecuado n"], t2["Inadecuado %"])]
t2["n (%) adecuado"] = [f"{a} ({b:.1f} %)" for a, b in zip(t2["Adecuado n"], t2["Adecuado %"])]
t2["p"] = ["" if i > 0 else p_txt(pv[v]) for v, i in
           zip(t2["Variable"], t2.groupby("Variable", sort=False).cumcount())]
t2["Variable"] = ["" if i > 0 else v for v, i in
                  zip(t2["Variable"], t2.groupby("Variable", sort=False).cumcount())]
t2 = t2[["Variable", "Categoría", "n (%) adecuado", "n (%) inadecuado", "p"]]

t3 = pd.DataFrame({
    "Factor": rp["Término"],
    "RP cruda (IC 95 %)": [f"{a:.2f} ({b:.2f}–{c:.2f})" for a, b, c in
                           zip(rp["RP crudo"], rp["IC95% inferior crudo"], rp["IC95% superior crudo"])],
    "p": [p_txt(x) for x in rp["p crudo"]],
    "RP ajustada (IC 95 %)": [f"{a:.2f} ({b:.2f}–{c:.2f})" for a, b, c in
                              zip(rp["RP ajustado"], rp["IC95% inferior ajustado"], rp["IC95% superior ajustado"])],
    "p ": [p_txt(x) for x in rp["p ajustado"]],
})
t1 = descriptivos[["Variable", "Media", "DE", "Mediana", "P25", "P75", "Mínimo", "Máximo"]]

def rpa(term):
    r = rp_ajustadas.set_index("Término").loc[term]
    return f"RPa = {r['RP']:.2f}; IC 95 %: {r['IC95% inferior']:.2f}–{r['IC95% superior']:.2f}"

readme_res = f"""# 05. Resultados

> Archivo generado automáticamente por `scripts/02_analisis_estadistico.py`.
> **Datos simulados con fines educativos.** No corresponden a pacientes reales.

## Hallazgo principal

De los **{n_tot} pacientes** con diabetes mellitus tipo 2, **{n_inad} ({prev['p']:.1f} %; IC 95 %: {prev['li']:.1f}–{prev['ls']:.1f} %)**
presentaron **control glucémico inadecuado** (HbA1c ≥ 7 %). La HbA1c media fue
{df.hba1c.mean():.2f} % (DE {df.hba1c.std():.2f}).

En el modelo de Poisson con varianza robusta, se asociaron de forma independiente al control inadecuado:

- **No adherencia al tratamiento** (test de Morisky-Green): {rpa('No adherente (vs. adherente)')}.
- **Inactividad física**: {rpa('Inactividad física (vs. activo)')}.
- **Uso de insulina** (sola o combinada): {rpa('Uso de insulina (vs. solo ADO)')}.

El tiempo de enfermedad ≥ 10 años, el estado nutricional, la edad ≥ 65 años y el sexo no mostraron
asociación estadísticamente significativa tras el ajuste. El grado de instrucción primaria mostró una
asociación limítrofe ({rpa('Grado de instrucción: Primaria (vs. superior)')}).

## Tabla 1. Variables numéricas (n = {n_tot})

{md_tabla(t1)}

## Tabla 2. Características según control glucémico (prueba chi cuadrado)

{md_tabla(t2)}

## Tabla 3. Factores asociados al control glucémico inadecuado (Poisson con varianza robusta)

{md_tabla(t3)}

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
   {(rp_ajustadas.set_index('Término').loc['No adherente (vs. adherente)', 'RP'] - 1) * 100:.0f} % mayor en
   los pacientes no adherentes, después de ajustar por las demás variables.
3. El **uso de insulina** probablemente refleja enfermedad más avanzada o intensificación tardía del
   tratamiento (confusión por indicación); no debe interpretarse como un efecto causal de la insulina.
4. La glucosa en ayunas se correlaciona fuertemente con la HbA1c (rho de Spearman = {r_s:.2f}; p < 0.001).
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
"""
(DIR_RES / "README.md").write_text(readme_res, encoding="utf-8")
print("README de resultados actualizado.")
