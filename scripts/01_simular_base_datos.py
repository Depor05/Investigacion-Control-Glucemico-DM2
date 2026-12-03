"""
01_simular_base_datos.py
------------------------------------------------------------------
Genera la base de datos SIMULADA del estudio:

  "Factores asociados al control glucémico inadecuado en pacientes con
   diabetes mellitus tipo 2 atendidos en consultorio externo de un
   hospital público de Lima Metropolitana, 2026"

IMPORTANTE: los datos son ficticios y se generan con fines
exclusivamente educativos (curso de Métodos Estadísticos). No
corresponden a pacientes reales.

Uso (desde la raíz del repositorio):
    python scripts/01_simular_base_datos.py

Salidas:
    03_base_de_datos/base_dm2_simulada.csv
    03_base_de_datos/base_dm2_simulada.xlsx
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEMILLA = 2026          # semilla fija -> resultados reproducibles
N = 260                 # tamaño de muestra calculado en el protocolo

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "03_base_de_datos"
SALIDA.mkdir(exist_ok=True)

rng = np.random.default_rng(SEMILLA)

# ---------------------------------------------------------------
# 1. Características sociodemográficas
# ---------------------------------------------------------------
edad = np.clip(np.round(rng.normal(60, 11, N)), 30, 88).astype(int)
sexo = rng.choice(["Femenino", "Masculino"], N, p=[0.58, 0.42])
instruccion = rng.choice(["Primaria", "Secundaria", "Superior"], N,
                         p=[0.30, 0.45, 0.25])
estado_civil = rng.choice(["Con pareja", "Sin pareja"], N, p=[0.62, 0.38])

# ---------------------------------------------------------------
# 2. Características clínicas
# ---------------------------------------------------------------
tiempo = np.round(rng.gamma(2.0, 4.0, N)).astype(int)
tiempo = np.clip(tiempo, 1, np.minimum(np.maximum(edad - 25, 1), 35))

imc = np.round(np.clip(rng.normal(28.8, 4.6, N), 18.5, 45.0), 1)
obesidad = imc >= 30

# Actividad física (>= 150 min/semana): menos frecuente en obesidad
p_activo = np.where(obesidad, 0.28, 0.44)
activo = rng.random(N) < p_activo

# Tratamiento: el uso de insulina aumenta con el tiempo de enfermedad
p_insulina = np.clip(0.15 + 0.025 * tiempo, 0, 0.75)
usa_insulina = rng.random(N) < p_insulina
solo_insulina = usa_insulina & (rng.random(N) < 0.30)
tratamiento = np.where(~usa_insulina, "ADO",
                       np.where(solo_insulina, "Insulina", "ADO + insulina"))

# Hipertensión arterial: más frecuente con la edad
p_hta = np.clip(0.10 + 0.006 * (edad - 30), 0, 0.85)
hta = rng.random(N) < p_hta

# ---------------------------------------------------------------
# 3. Adherencia: test de Morisky-Green-Levine (4 ítems)
#    Respuestas "correctas" (adherente): No, Sí, No, No
# ---------------------------------------------------------------
adherente = rng.random(N) < 0.47
mg = np.zeros((N, 4), dtype=bool)            # True = respuesta correcta
mg[adherente] = True
for i in np.where(~adherente)[0]:
    fallas = rng.choice(4, size=rng.integers(1, 4), replace=False)
    fila = np.ones(4, dtype=bool)
    fila[fallas] = False
    mg[i] = fila

correcta = ["No", "Sí", "No", "No"]
incorrecta = ["Sí", "No", "Sí", "Sí"]
items = {f"mg{k+1}": np.where(mg[:, k], correcta[k], incorrecta[k])
         for k in range(4)}

# ---------------------------------------------------------------
# 4. Desenlace: hemoglobina glucosilada (HbA1c, %) y glucosa en ayunas
# ---------------------------------------------------------------
hba1c = (6.00
         + 0.85 * (~adherente)
         + 0.045 * tiempo
         + 0.45 * (~activo)
         + 0.55 * usa_insulina
         + 0.25 * obesidad
         - 0.35 * (edad >= 65)
         + 0.15 * (instruccion == "Primaria")
         + rng.normal(0, 1.15, N))
hba1c = np.round(np.clip(hba1c, 5.2, 14.0), 1)

# Relación HbA1c-glucosa media (ADAG) con variabilidad individual
glucosa = np.round(np.clip(28.7 * hba1c - 46.7 + rng.normal(0, 22, N),
                           70, 450)).astype(int)

# ---------------------------------------------------------------
# 5. Ensamblar la base
# ---------------------------------------------------------------
base = pd.DataFrame({
    "id": [f"DM2-{i:03d}" for i in range(1, N + 1)],
    "edad": edad,
    "sexo": sexo,
    "grado_instruccion": instruccion,
    "estado_civil": estado_civil,
    "tiempo_enfermedad": tiempo,
    "imc": imc,
    "actividad_fisica": np.where(activo, "Activo", "Inactivo"),
    "tratamiento": tratamiento,
    "hipertension": np.where(hta, "Sí", "No"),
    **items,
    "glucosa_ayunas": glucosa,
    "hba1c": hba1c,
})

# Variables derivadas (también se recalculan en el script de análisis)
base["estado_nutricional"] = pd.cut(base["imc"], [0, 24.99, 29.99, 99],
                                    labels=["Normal", "Sobrepeso", "Obesidad"])
base["adherencia"] = np.where(adherente, "Adherente", "No adherente")
base["control_glucemico"] = np.where(base["hba1c"] >= 7.0,
                                     "Inadecuado", "Adecuado")

base.to_csv(SALIDA / "base_dm2_simulada.csv", index=False, encoding="utf-8-sig")
with pd.ExcelWriter(SALIDA / "base_dm2_simulada.xlsx", engine="openpyxl") as xw:
    base.to_excel(xw, sheet_name="Base", index=False)
    ws = xw.sheets["Base"]
    ws.freeze_panes = "B2"
    for col in ws.columns:
        ancho = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(max(ancho + 2, 8), 22)

print(f"Base simulada generada: {len(base)} pacientes")
print(base["control_glucemico"].value_counts(normalize=True).round(3))
