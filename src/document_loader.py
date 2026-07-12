import fitz
from pathlib import Path


def cargar_documentos(carpeta="documents"):
    documentos = []

    ruta = Path(carpeta)

    for archivo in ruta.glob("*.pdf"):
        pdf = fitz.open(archivo)

        texto = ""

        for pagina in pdf:
            texto += pagina.get_text()

        documentos.append({
            "nombre": archivo.stem,
            "texto": texto
        })

    return documentos