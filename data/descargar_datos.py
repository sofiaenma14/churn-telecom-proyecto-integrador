"""Descarga del dataset Telco Customer Churn.

Uso (desde la carpeta principal del repositorio):
    python data/descargar_datos.py

Qué hace:
1. Si el archivo ya está en data/ y su código SHA256 es el correcto, no descarga nada.
2. Si falta o cambió, lo descarga de una copia pública y comprueba el código SHA256.
3. Si ninguna copia funciona, explica cómo bajarlo a mano desde Kaggle.
"""

import hashlib
import sys
import urllib.request
from pathlib import Path

# Archivo del proyecto y su código de verificación (el mismo del diccionario de datos)
CARPETA_DATOS = Path(__file__).resolve().parent
ARCHIVO = CARPETA_DATOS / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
SHA256_ESPERADO = "88be4b93fbe0cc83421af1c503794c97c342eca914c1576db7c276e61d61358a"

# Fuente original (pide iniciar sesión en Kaggle, por eso no se descarga desde aquí)
ENLACE_KAGGLE = "https://www.kaggle.com/datasets/blastchar/telco-customer-churn"

# Copias públicas del mismo archivo, en orden de preferencia.
# La copia de IBM trae saltos de línea distintos; se ajustan para que quede igual a la de Kaggle.
FUENTES = [
    {
        "nombre": "copia del repositorio del proyecto (GitHub)",
        "url": "https://raw.githubusercontent.com/sofiaenma14/churn-telecom-proyecto-integrador/main/data/WA_Fn-UseC_-Telco-Customer-Churn.csv",
        "ajustar_saltos": False,
    },
    {
        "nombre": "copia pública de IBM (GitHub)",
        "url": "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv",
        "ajustar_saltos": True,
    },
]


def codigo_sha256(contenido):
    """Devuelve el código SHA256 de un contenido en bytes."""
    return hashlib.sha256(contenido).hexdigest()


def archivo_correcto():
    """True si el archivo ya existe y no cambió."""
    return ARCHIVO.exists() and codigo_sha256(ARCHIVO.read_bytes()) == SHA256_ESPERADO


def descargar():
    """Deja el dataset en data/ y devuelve su ruta."""
    if archivo_correcto():
        print("El archivo ya está en data/ y su código SHA256 coincide. No se descarga nada.")
        return ARCHIVO

    for fuente in FUENTES:
        print("Descargando desde la", fuente["nombre"], "...")
        try:
            with urllib.request.urlopen(fuente["url"], timeout=60) as respuesta:
                contenido = respuesta.read()
        except Exception as error:
            print("  No se pudo descargar:", error)
            continue

        # Kaggle usa saltos de línea de Windows (\r\n); la copia de IBM usa \n
        if fuente["ajustar_saltos"]:
            contenido = contenido.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")

        if codigo_sha256(contenido) != SHA256_ESPERADO:
            print("  El archivo descargado no coincide con el original. Se prueba la siguiente copia.")
            continue

        ARCHIVO.write_bytes(contenido)
        print("Listo:", ARCHIVO.name, "guardado en data/. Código SHA256 verificado.")
        return ARCHIVO

    raise RuntimeError(
        "No se pudo descargar el dataset. Bájalo a mano desde " + ENLACE_KAGGLE
        + " y guarda el archivo WA_Fn-UseC_-Telco-Customer-Churn.csv dentro de la carpeta data/."
    )


if __name__ == "__main__":
    try:
        descargar()
    except RuntimeError as error:
        print(error)
        sys.exit(1)
