"""
03_actualizar_informe.py
------------------------------------------------------------------
Mantiene sincronizado el informe final elaborado por los alumnos
(06_informe_final/Informe_final_control_glucemico_DM2.docx):

  1. Reemplaza las figuras 1 a 4 del informe por las versiones actuales
     de 05_resultados/figuras (solo si cambiaron).
  2. Exporta el informe a PDF con LibreOffice cuando el Word es más
     reciente que el PDF o cuando se actualizaron las figuras.

El texto del informe no se modifica.

Uso (desde la raíz del repositorio):
    python scripts/03_actualizar_informe.py
"""
import posixpath
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOCX = RAIZ / "06_informe_final" / "Informe_final_control_glucemico_DM2.docx"
PDF = DOCX.with_suffix(".pdf")
FIGURAS = [RAIZ / "05_resultados" / "figuras" / f for f in (
    "fig1_distribucion_hba1c.png",
    "fig2_control_inadecuado_por_factor.png",
    "fig3_hba1c_por_tratamiento.png",
    "fig4_forest_rp_ajustadas.png",
)]
PRIMERA_FIGURA = 1   # la imagen 0 del documento es el logo de la portada


def imagenes_en_orden(z):
    """Rutas (dentro del .docx) de las imágenes en el orden en que aparecen."""
    doc = z.read("word/document.xml").decode("utf-8")
    rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
    destino = {}
    for rel in re.findall(r"<Relationship\b[^>]*>", rels):
        rid = re.search(r'Id="([^"]+)"', rel)
        tgt = re.search(r'Target="([^"]+)"', rel)
        if rid and tgt:
            destino[rid.group(1)] = posixpath.normpath(posixpath.join("word", tgt.group(1)))
    orden = []
    for rid in re.findall(r'r:embed="([^"]+)"', doc):
        ruta = destino.get(rid)
        if ruta and ruta not in orden:
            orden.append(ruta)
    return orden


def actualizar_figuras():
    with zipfile.ZipFile(DOCX) as z:
        orden = imagenes_en_orden(z)
        objetivo = orden[PRIMERA_FIGURA:PRIMERA_FIGURA + len(FIGURAS)]
        reemplazos = {ruta: fig.read_bytes() for ruta, fig in zip(objetivo, FIGURAS)
                      if fig.exists() and z.read(ruta) != fig.read_bytes()}
        if not reemplazos:
            print("Las figuras del informe ya están actualizadas.")
            return False
        temporal = DOCX.with_suffix(".tmp")
        with zipfile.ZipFile(temporal, "w", zipfile.ZIP_DEFLATED) as zo:
            for item in z.infolist():
                datos = reemplazos.get(item.filename, z.read(item.filename))
                zo.writestr(item, datos)
    temporal.replace(DOCX)
    print(f"Figuras actualizadas en el informe: {len(reemplazos)}")
    return True


def fecha_commit(ruta):
    """Fecha (epoch) del último commit que modificó el archivo; 0 si no hay git."""
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%ct", "--", str(ruta)],
                           cwd=RAIZ, capture_output=True, text=True, check=True)
        return int(r.stdout.strip() or 0)
    except (OSError, subprocess.CalledProcessError, ValueError):
        return 0


def exportar_pdf():
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("LibreOffice no está instalado: se omitió la exportación a PDF.")
        return
    r = subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir",
                        str(PDF.parent), str(DOCX)], capture_output=True, text=True)
    if PDF.exists():
        print(f"PDF generado: {PDF.relative_to(RAIZ)}")
    else:
        print("No se pudo exportar a PDF:", r.stderr[-500:])


if __name__ == "__main__":
    cambiaron = actualizar_figuras()
    if cambiaron or not PDF.exists() or fecha_commit(DOCX) > fecha_commit(PDF):
        exportar_pdf()
    else:
        print("El PDF ya corresponde a la versión actual del informe.")
