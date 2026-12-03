"""
03_generar_informe.py
------------------------------------------------------------------
Genera el informe final en Word (.docx) y, si LibreOffice está
instalado, también en PDF, a partir de los resultados calculados por
02_analisis_estadistico.py (05_resultados/resumen_resultados.json).

Uso (desde la raíz del repositorio):
    python scripts/03_generar_informe.py

Salidas:
    06_informe_final/Informe_final_control_glucemico_DM2.docx
    06_informe_final/Informe_final_control_glucemico_DM2.pdf
"""
import json
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

RAIZ = Path(__file__).resolve().parents[1]
RES = json.loads((RAIZ / "05_resultados" / "resumen_resultados.json").read_text(encoding="utf-8"))
FIG = RAIZ / "05_resultados" / "figuras"
SALIDA = RAIZ / "06_informe_final"
SALIDA.mkdir(exist_ok=True)
NOMBRE = "Informe_final_control_glucemico_DM2"

FUENTE = "Arial"
AZUL_OSCURO = RGBColor(0x1F, 0x4E, 0x79)

# ------------------------------------------------------------------
# Datos clave
# ------------------------------------------------------------------
N = RES["n"]
PV = RES["prevalencia"]
RP = {r["Término"]: r for r in RES["rp"]}
DESC = {d["Variable"]: d for d in RES["descriptivos"]}
FREC = {(f["Variable"], f["Categoría"]): f for f in RES["frecuencias"]}
BIV = RES["bivariado_cat"]


def rpa(term, cruda=False):
    r = RP[term]
    k = "crudo" if cruda else "ajustado"
    return (f"RP{'c' if cruda else 'a'} = {r['RP ' + k]:.2f}; "
            f"IC 95 %: {r['IC95% inferior ' + k]:.2f}–{r['IC95% superior ' + k]:.2f}")


def pct(var, cat):
    f = FREC[(var, cat)]
    return f"{f['n']} ({f['%']:.1f} %)"


def p_txt(p):
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


# ------------------------------------------------------------------
# Utilidades de formato
# ------------------------------------------------------------------
doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for lado in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, lado, Cm(2.5))

normal = doc.styles["Normal"]
normal.font.name = FUENTE
normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), FUENTE)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15

for nivel, tam in ((1, 14), (2, 12), (3, 11)):
    st = doc.styles[f"Heading {nivel}"]
    st.font.name = FUENTE
    st.font.size = Pt(tam)
    st.font.bold = True
    st.font.italic = False
    st.font.color.rgb = AZUL_OSCURO
    rfonts = st.element.rPr.rFonts
    for atr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(atr), FUENTE)
    for atr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(atr)) is not None:
            del rfonts.attrib[qn(atr)]
    st.paragraph_format.space_before = Pt(14 if nivel == 1 else 10)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True


def parrafo(texto, negrita=False, centrado=False, cursiva=False, tam=None, justificado=True):
    p = doc.add_paragraph()
    if centrado:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif justificado:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    # Permite **negrita** simple dentro del texto
    partes = texto.split("**")
    for i, parte in enumerate(partes):
        r = p.add_run(parte)
        r.bold = negrita or (i % 2 == 1)
        r.italic = cursiva
        if tam:
            r.font.size = Pt(tam)
    return p


def vineta(texto):
    p = doc.add_paragraph(style="List Bullet")
    partes = texto.split("**")
    for i, parte in enumerate(partes):
        p.add_run(parte).bold = (i % 2 == 1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def sombrear(celda, color):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def tabla(encabezados, filas, anchos_cm, titulo, nota=None):
    cap = doc.add_paragraph()
    r = cap.add_run(titulo)
    r.bold = True
    r.font.size = Pt(10)
    cap.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(encabezados))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(encabezados):
        c = t.rows[0].cells[i]
        c.text = ""
        run = c.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        sombrear(c, "1F4E79")
    for k, fila in enumerate(filas):
        celdas = t.add_row().cells
        for i, v in enumerate(fila):
            celdas[i].text = ""
            run = celdas[i].paragraphs[0].add_run(str(v))
            run.font.size = Pt(9)
            if k % 2 == 1:
                sombrear(celdas[i], "EEF3F8")
    for i, ancho in enumerate(anchos_cm):
        t.columns[i].width = Cm(ancho)          # w:gridCol (lo usa LibreOffice)
    tblPr = t._tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(sum(anchos_cm) / 2.54 * 1440)))
    tblW.set(qn("w:type"), "dxa")
    for fila in t.rows:
        for i, ancho in enumerate(anchos_cm):
            fila.cells[i].width = Cm(ancho)     # w:tcW (lo usa Word)
        trPr = fila._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        trPr.append(cant)
    if nota:
        p = doc.add_paragraph()
        rn = p.add_run(nota)
        rn.italic = True
        rn.font.size = Pt(8.5)
    doc.add_paragraph()
    return t


def figura(archivo, titulo, ancho_cm=15.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(FIG / archivo), width=Cm(ancho_cm))
    p.paragraph_format.keep_with_next = True
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rc = c.add_run(titulo)
    rc.italic = True
    rc.font.size = Pt(9)


def salto():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# ------------------------------------------------------------------
# Portada
# ------------------------------------------------------------------
for _ in range(3):
    doc.add_paragraph()
parrafo("UNIVERSIDAD PRIVADA SAN JUAN BAUTISTA", negrita=True, centrado=True, tam=13)
parrafo("Curso de Métodos Estadísticos", centrado=True, tam=12)
for _ in range(3):
    doc.add_paragraph()
parrafo("INFORME FINAL DE INVESTIGACIÓN", negrita=True, centrado=True, tam=14)
parrafo("Factores asociados al control glucémico inadecuado en pacientes con diabetes "
        "mellitus tipo 2 atendidos en consultorio externo de un hospital público de "
        "Lima Metropolitana, 2026", negrita=True, centrado=True, tam=13)
for _ in range(2):
    doc.add_paragraph()
parrafo("Estudio observacional, analítico, de corte transversal", centrado=True, cursiva=True)
for _ in range(4):
    doc.add_paragraph()
parrafo("Autor(a): [Nombre del estudiante]", centrado=True)
parrafo("Docente: [Nombre del docente]", centrado=True)
parrafo("Lima, Perú – 2026", centrado=True)
for _ in range(3):
    doc.add_paragraph()
aviso = parrafo("Aviso: la base de datos utilizada es SIMULADA y se generó con fines "
                "exclusivamente educativos. Los resultados no corresponden a pacientes reales "
                "y no deben usarse para tomar decisiones clínicas.", cursiva=True, centrado=True, tam=9)
salto()

# ------------------------------------------------------------------
# Resumen
# ------------------------------------------------------------------
doc.add_heading("Resumen", level=1)
parrafo(f"**Objetivo:** determinar la prevalencia de control glucémico inadecuado y sus factores "
        f"asociados en pacientes con diabetes mellitus tipo 2 (DM2) atendidos en consultorio externo "
        f"de un hospital público de Lima Metropolitana.")
parrafo(f"**Métodos:** estudio observacional, analítico y transversal con {N} pacientes adultos con DM2 "
        f"(base de datos simulada con fines educativos). El control glucémico inadecuado se definió como "
        f"HbA1c ≥ 7 %. La adherencia se midió con el test de Morisky-Green-Levine. Se calcularon razones "
        f"de prevalencia (RP) crudas y ajustadas con regresión de Poisson con varianza robusta.")
parrafo(f"**Resultados:** la prevalencia de control inadecuado fue {PV['p']:.1f} % "
        f"(IC 95 %: {PV['li']:.1f}–{PV['ls']:.1f}). Se asociaron de forma independiente la no adherencia "
        f"({rpa('No adherente (vs. adherente)')}), la inactividad física "
        f"({rpa('Inactividad física (vs. activo)')}) y el uso de insulina "
        f"({rpa('Uso de insulina (vs. solo ADO)')}).")
parrafo("**Conclusiones:** cerca de dos de cada tres pacientes no alcanzaron la meta de HbA1c. "
        "La no adherencia y la inactividad física son factores modificables que deben priorizarse "
        "en la consulta y en los programas educativos.")
parrafo("**Palabras clave (DeCS):** diabetes mellitus tipo 2; hemoglobina A glucada; control glucémico; "
        "cumplimiento de la medicación; ejercicio físico; Perú.")

# ------------------------------------------------------------------
# 1. Introducción
# ------------------------------------------------------------------
doc.add_heading("1. Introducción", level=1)
parrafo("La diabetes mellitus es una de las principales causas de morbilidad y mortalidad en el mundo. "
        "Según la 11.ª edición del Atlas de la Federación Internacional de Diabetes, en 2024 el 11,1 % "
        "de los adultos de 20 a 79 años vivía con diabetes, es decir, 589 millones de personas, y se "
        "proyectan 853 millones para 2050 (1,2). En el Perú, el mismo Atlas estima 1,3 millones de "
        "adultos con diabetes y una prevalencia estandarizada por edad de 6,4 % (2). El estudio "
        "PERUDIAB estimó una prevalencia de 7,0 % en adultos urbanos y de 8,4 % en Lima Metropolitana (3), "
        "y la ENDES 2025 reportó que alrededor del 5 % de la población de 15 años a más tiene un "
        "diagnóstico médico de diabetes (4).")
parrafo("El objetivo central del tratamiento es mantener un control glucémico adecuado. Los Estándares "
        "de Atención de la Asociación Americana de Diabetes (ADA) 2026 recomiendan una meta de HbA1c "
        "menor de 7 % para la mayoría de adultos no gestantes (5). Sin embargo, en un hospital público "
        "de Lima cerca del 68 % de los pacientes ambulatorios no alcanzaba esta meta (6), y en una cohorte "
        "multicéntrica peruana solo el 58 % la logró al año del diagnóstico (7). Una revisión sistemática "
        "reciente en países de ingresos bajos y medianos encontró que más de dos tercios de las personas "
        "con DM2 presentan control inadecuado, asociado, entre otros factores, a la no adherencia al "
        "tratamiento y a la inactividad física (8).")
parrafo("Identificar los factores asociados al mal control en la población atendida permite orientar "
        "intervenciones de bajo costo. Por ello, el objetivo de este estudio fue determinar la "
        "prevalencia de control glucémico inadecuado y sus factores asociados en pacientes con DM2 "
        "atendidos en consultorio externo.")

# ------------------------------------------------------------------
# 2. Métodos
# ------------------------------------------------------------------
doc.add_heading("2. Métodos", level=1)
doc.add_heading("2.1 Diseño y población", level=2)
parrafo("Estudio observacional, analítico y de corte transversal. La población estuvo conformada por "
        "adultos con DM2 atendidos en el consultorio externo de endocrinología de un hospital público "
        "de Lima Metropolitana. Se incluyeron pacientes de 30 años a más, con al menos un año de "
        "diagnóstico y una HbA1c registrada en los últimos tres meses; se excluyeron gestantes, "
        "pacientes con enfermedad renal crónica estadio 4–5, anemia severa o hemoglobinopatías que "
        "alteran la HbA1c.")
doc.add_heading("2.2 Tamaño de muestra", level=2)
parrafo("Se aplicó la fórmula para estimar una proporción: n = Z²·p·q / d², con Z = 1,96, "
        "p = 0,68 (6) y precisión d = 0,06, obteniéndose 233 pacientes; con 10 % de pérdidas, "
        "la muestra final fue de 260 pacientes, seleccionados por muestreo aleatorio sistemático.")
doc.add_heading("2.3 Variables e instrumentos", level=2)
parrafo("La variable dependiente fue el control glucémico: adecuado (HbA1c < 7 %) o inadecuado "
        "(HbA1c ≥ 7 %) (5). Las variables independientes fueron: edad, sexo, grado de instrucción, "
        "estado civil, tiempo de enfermedad, índice de masa corporal (IMC), actividad física "
        "(≥ 150 minutos semanales de actividad moderada) (9), tipo de tratamiento, hipertensión "
        "arterial y adherencia terapéutica, medida con el test de Morisky-Green-Levine de cuatro "
        "ítems (10). Los datos se registraron en una ficha de recolección (carpeta 02_instrumentos).")
doc.add_heading("2.4 Análisis estadístico", level=2)
parrafo("Las variables categóricas se describieron con frecuencias y porcentajes, y las numéricas con "
        "media y desviación estándar o mediana y rango intercuartílico, según la prueba de "
        "Shapiro-Wilk. En el análisis bivariado se usaron la prueba chi cuadrado, la t de Student "
        "(Welch) y la U de Mann-Whitney. Para estimar la fuerza de asociación se calcularon razones "
        "de prevalencia (RP) crudas y ajustadas mediante regresión de Poisson con varianza robusta, "
        "recomendada en estudios transversales con desenlaces frecuentes (11). Se consideró "
        "significativo un valor p < 0,05. El análisis se realizó en Python (pandas, SciPy) con "
        "scripts reproducibles disponibles en la carpeta scripts del repositorio.")
doc.add_heading("2.5 Aspectos éticos", level=2)
parrafo("El protocolo se diseñó según la Declaración de Helsinki (12). En una ejecución real se "
        "requeriría la aprobación de un comité de ética institucional, consentimiento informado y "
        "anonimización de los datos. En este ejercicio académico se utilizó una base simulada, por lo "
        "que no se recolectó información de personas reales.")

# ------------------------------------------------------------------
# 3. Resultados
# ------------------------------------------------------------------
doc.add_heading("3. Resultados", level=1)
edad = DESC["Edad (años)"]
hba = DESC["HbA1c (%)"]
tiem = DESC["Tiempo de enfermedad (años)"]
imc = DESC["IMC (kg/m²)"]
parrafo(f"Se analizaron {N} pacientes. La edad media fue {edad['Media']:.1f} años (DE {edad['DE']:.1f}); "
        f"{pct('Sexo', 'Femenino')} fueron mujeres. La mediana del tiempo de enfermedad fue "
        f"{tiem['Mediana']:.0f} años (RIC {tiem['P25']:.0f}–{tiem['P75']:.0f}) y el IMC medio fue "
        f"{imc['Media']:.1f} kg/m² (DE {imc['DE']:.1f}); {pct('Estado nutricional (IMC)', 'Obesidad')} "
        f"tenía obesidad. El {FREC[('Adherencia (Morisky-Green)', 'No adherente')]['%']:.1f} % fue no "
        f"adherente y el {FREC[('Actividad física', 'Inactivo')]['%']:.1f} % era físicamente inactivo "
        f"(Tabla 1).")
parrafo(f"La HbA1c media fue {hba['Media']:.2f} % (DE {hba['DE']:.2f}). La prevalencia de control "
        f"glucémico inadecuado fue **{PV['p']:.1f} %** (IC 95 %: {PV['li']:.1f}–{PV['ls']:.1f}) "
        f"(Figura 1).")

filas_t1 = []
for f in RES["frecuencias"]:
    if f["Variable"] == "Control glucémico (HbA1c)":
        continue
    filas_t1.append([f["Variable"], f["Categoría"], f["n"], f"{f['%']:.1f}"])
previo = None
for fila in filas_t1:
    if fila[0] == previo:
        fila[0] = ""
    else:
        previo = fila[0]
tabla(["Variable", "Categoría", "n", "%"], filas_t1, [6.0, 5.0, 2.0, 2.0],
      f"Tabla 1. Características de los pacientes con DM2 (n = {N})")

figura("fig1_distribucion_hba1c.png", "Figura 1. Distribución de la HbA1c según control glucémico.")

parrafo("En el análisis bivariado (Tabla 2), el control inadecuado fue más frecuente en los pacientes "
        "no adherentes, físicamente inactivos y en quienes usaban insulina. No se encontraron "
        "diferencias significativas según sexo, grupo de edad, estado civil, tiempo de enfermedad, "
        "estado nutricional ni hipertensión arterial.")

filas_t2, previo = [], None
pvals = {}
for b in BIV:
    pvals.setdefault(b["Variable"], b["p"])
for b in BIV:
    primera = b["Variable"] != previo
    filas_t2.append([b["Variable"] if primera else "", b["Categoría"],
                     f"{b['Adecuado n']} ({b['Adecuado %']:.1f})",
                     f"{b['Inadecuado n']} ({b['Inadecuado %']:.1f})",
                     p_txt(pvals[b["Variable"]]) if primera else ""])
    previo = b["Variable"]
tabla(["Variable", "Categoría", "Adecuado n (%)", "Inadecuado n (%)", "p"], filas_t2,
      [4.6, 3.4, 3.0, 3.0, 1.6], "Tabla 2. Características según control glucémico",
      "Porcentajes por fila. p: prueba chi cuadrado de independencia.")

figura("fig2_control_inadecuado_por_factor.png",
       "Figura 2. Porcentaje de control inadecuado según adherencia, actividad física, insulina y tiempo de enfermedad.")

parrafo("La HbA1c fue mayor en los pacientes que recibían insulina, sola o combinada con antidiabéticos "
        "orales, que en quienes recibían solo antidiabéticos orales (Figura 3).")

figura("fig3_hba1c_por_tratamiento.png", "Figura 3. HbA1c según esquema de tratamiento.", 14)

parrafo(f"En el modelo ajustado (Tabla 3, Figura 4), la no adherencia "
        f"({rpa('No adherente (vs. adherente)')}), la inactividad física "
        f"({rpa('Inactividad física (vs. activo)')}) y el uso de insulina "
        f"({rpa('Uso de insulina (vs. solo ADO)')}) se asociaron de manera independiente al control "
        f"inadecuado. El grado de instrucción primaria mostró una asociación limítrofe "
        f"({rpa('Grado de instrucción: Primaria (vs. superior)')}).")

filas_t3 = []
for r in RES["rp"]:
    filas_t3.append([r["Término"],
                     f"{r['RP crudo']:.2f} ({r['IC95% inferior crudo']:.2f}–{r['IC95% superior crudo']:.2f})",
                     p_txt(r["p crudo"]),
                     f"{r['RP ajustado']:.2f} ({r['IC95% inferior ajustado']:.2f}–{r['IC95% superior ajustado']:.2f})",
                     p_txt(r["p ajustado"])])
tabla(["Factor", "RP cruda (IC 95 %)", "p", "RP ajustada (IC 95 %)", "p"], filas_t3,
      [5.6, 3.2, 1.6, 3.2, 1.6],
      "Tabla 3. Factores asociados al control glucémico inadecuado (Poisson con varianza robusta)",
      "RP: razón de prevalencia. Modelo ajustado por todas las variables de la tabla. ADO: antidiabéticos orales.")

figura("fig4_forest_rp_ajustadas.png", "Figura 4. Razones de prevalencia ajustadas con IC 95 %.")

# ------------------------------------------------------------------
# 4. Discusión
# ------------------------------------------------------------------
doc.add_heading("4. Discusión", level=1)
parrafo(f"La prevalencia de control glucémico inadecuado ({PV['p']:.1f} %) es similar a la reportada "
        "por Huayanay-Espinoza et al. en el Hospital Cayetano Heredia (alrededor de 68 %) (6) y "
        "consistente con la revisión sistemática de países de ingresos bajos y medianos (8). Es mayor "
        "que la proporción sin meta al año del diagnóstico en la cohorte multicéntrica de Rocca et al. "
        "(aproximadamente 42 %) (7), lo que puede explicarse porque la presente muestra incluye "
        "pacientes con más años de enfermedad.")
parrafo("La no adherencia fue el factor de mayor magnitud, en línea con la evidencia que la identifica "
        "como un determinante modificable del mal control (8). La inactividad física también se "
        "asoció al control inadecuado, como en el estudio de Lima, donde la actividad física mínima se "
        "relacionó con peor control (6). La asociación con el uso de insulina debe interpretarse con "
        "cautela: es probable que refleje una enfermedad más avanzada o una intensificación tardía del "
        "tratamiento (confusión por indicación), y no un efecto causal del fármaco.")
parrafo("A diferencia de otros reportes nacionales, el tiempo de enfermedad no se asoció de forma "
        "significativa tras el ajuste (6,13), posiblemente porque gran parte de su efecto se expresa "
        "a través del uso de insulina, que se incluyó en el mismo modelo.")
doc.add_heading("Limitaciones", level=2)
for txt in [
    "El diseño transversal no permite establecer relaciones causales ni temporalidad.",
    "La adherencia se midió por autorreporte, lo que puede sobrestimar el cumplimiento.",
    "Los datos son simulados con fines didácticos; los resultados no son generalizables.",
    "No se incluyeron variables como dieta, depresión, nivel socioeconómico o acceso a medicamentos.",
]:
    vineta(txt)

# ------------------------------------------------------------------
# 5. Conclusiones y recomendaciones
# ------------------------------------------------------------------
doc.add_heading("5. Conclusiones", level=1)
vineta(f"Cerca de dos de cada tres pacientes con DM2 ({PV['p']:.1f} %) presentaron control glucémico inadecuado.")
vineta("La no adherencia al tratamiento, la inactividad física y el uso de insulina se asociaron de forma "
       "independiente al control inadecuado.")
vineta("Sexo, edad, estado nutricional, hipertensión arterial y tiempo de enfermedad no mostraron asociación "
       "significativa en el modelo ajustado.")
doc.add_heading("6. Recomendaciones", level=1)
vineta("Aplicar de rutina el test de Morisky-Green en la consulta e implementar estrategias de mejora de la "
       "adherencia (educación, simplificación del esquema, recordatorios).")
vineta("Incorporar la prescripción de actividad física (≥ 150 min/semana) en el plan terapéutico.")
vineta("Evaluar la intensificación oportuna del tratamiento para reducir la inercia terapéutica.")
vineta("Replicar el estudio con datos reales, con aprobación ética y diseño longitudinal.")

# ------------------------------------------------------------------
# 7. Referencias
# ------------------------------------------------------------------
doc.add_heading("7. Referencias bibliográficas", level=1)
REFERENCIAS = [
    "Genitsaridi I, Salpea P, Salim A, Sajjadi SF, Tomic D, James S, et al. 11th edition of the IDF "
    "Diabetes Atlas: global, regional, and national diabetes prevalence estimates for 2024 and "
    "projections for 2050. Lancet Diabetes Endocrinol. 2026;14(2):149-56.",
    "International Diabetes Federation. IDF Diabetes Atlas. 11th ed. Brussels: IDF; 2025. "
    "Disponible en: https://diabetesatlas.org",
    "Seclen SN, Rosas ME, Arias AJ, Huayta E, Medina CA. Prevalence of diabetes and impaired fasting "
    "glucose in Peru: report from PERUDIAB, a national urban population-based longitudinal study. "
    "BMJ Open Diabetes Res Care. 2015;3(1):e000110. doi:10.1136/bmjdrc-2015-000110",
    "Instituto Nacional de Estadística e Informática. Perú: Enfermedades no transmisibles y "
    "transmisibles, 2025. Lima: INEI; 2026.",
    "American Diabetes Association Professional Practice Committee. 6. Glycemic goals, hypoglycemia, "
    "and hyperglycemic crises: Standards of Care in Diabetes—2026. Diabetes Care. "
    "2026;49(Suppl 1):S132-49. doi:10.2337/dc26-S006",
    "Huayanay-Espinoza IE, Guerra-Castañon F, Lazo-Porras M, Castaneda-Guarderas A, Thomas NJ, "
    "Garcia-Guarniz AL, et al. Metabolic control in patients with type 2 diabetes mellitus in a "
    "public hospital in Peru: a cross-sectional study in a low-middle income country. PeerJ. "
    "2016;4:e2577. doi:10.7717/peerj.2577",
    "Rocca J, Sánchez C, Bardales D, González J, Torres L, Burga JL, et al. Logro de control "
    "metabólico temprano en adultos con diabetes mellitus tipo 2 en Perú. Acta Med Peru. "
    "2023;40(1):31-9. doi:10.35663/amp.2023.401.2554",
    "Siddiquea BN, Magliano DJ, Chowdhury HA, Chowdhury MRK, Afroz A, Shah SS, et al. Glycaemic "
    "control and its related factors among people with type 2 diabetes in low- and middle-income "
    "countries: a systematic review and meta-analysis. Front Clin Diabetes Healthc. "
    "2025;6:1695235. doi:10.3389/fcdhc.2025.1695235",
    "Bull FC, Al-Ansari SS, Biddle S, Borodulin K, Buman MP, Cardon G, et al. World Health "
    "Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. "
    "2020;54(24):1451-62. doi:10.1136/bjsports-2020-102955",
    "Morisky DE, Green LW, Levine DM. Concurrent and predictive validity of a self-reported measure "
    "of medication adherence. Med Care. 1986;24(1):67-74. doi:10.1097/00005650-198601000-00007",
    "Barros AJD, Hirakata VN. Alternatives for logistic regression in cross-sectional studies: an "
    "empirical comparison of models that directly estimate the prevalence ratio. BMC Med Res "
    "Methodol. 2003;3:21. doi:10.1186/1471-2288-3-21",
    "World Medical Association. World Medical Association Declaration of Helsinki: ethical "
    "principles for medical research involving human participants. JAMA. Publicado en línea el "
    "19 de octubre de 2024. doi:10.1001/jama.2024.21972",
    "Fernández Retamozo R. Factores sociodemográficos y clínicos asociados al control glicémico en "
    "pacientes con diabetes mellitus tipo 2 en el Hospital Carlos Lanfranco La Hoz en el año "
    "2023-2024 [tesis de pregrado]. Lima: Universidad Privada San Juan Bautista; 2026.",
]
for i, ref in enumerate(REFERENCIAS, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    r = p.add_run(f"{i}.\t{ref}")
    r.font.size = Pt(10)

# Pie de página con número de página
pie = sec.footer.paragraphs[0]
pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = pie.add_run()
for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
    if tipo:
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), tipo)
    else:
        el = OxmlElement("w:instrText")
        el.set(qn("xml:space"), "preserve")
        el.text = texto
    run._r.append(el)
run.font.size = Pt(9)

docx_path = SALIDA / f"{NOMBRE}.docx"
doc.save(docx_path)
print(f"Informe Word generado: {docx_path.relative_to(RAIZ)}")

# ------------------------------------------------------------------
# Conversión a PDF con LibreOffice (si está disponible)
# ------------------------------------------------------------------
soffice = shutil.which("soffice") or shutil.which("libreoffice")
if soffice:
    r = subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir",
                        str(SALIDA), str(docx_path)], capture_output=True, text=True)
    if (SALIDA / f"{NOMBRE}.pdf").exists():
        print(f"Informe PDF generado: 06_informe_final/{NOMBRE}.pdf")
    else:
        print("No se pudo convertir a PDF:", r.stderr[-500:])
else:
    print("LibreOffice no está instalado: se omitió la conversión a PDF.")
