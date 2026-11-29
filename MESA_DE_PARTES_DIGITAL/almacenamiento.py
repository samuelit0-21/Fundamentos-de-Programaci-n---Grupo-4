
# MESA DE PARTES DIGITAL

import json
import os

# Ruta del archivo donde se guardan los expedientes
RUTA_ARCHIVO = os.path.join(
    os.path.dirname(__file__),
    "expedientes.json"
)


def cargar_expedientes():
    """Carga los expedientes guardados en el archivo JSON."""

    if not os.path.exists(RUTA_ARCHIVO):
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
            expedientes = json.load(archivo)

        return expedientes

    except (json.JSONDecodeError, OSError):
        print("Error al cargar los expedientes.")
        return []


def guardar_expedientes(expedientes):
    """Guarda los expedientes en el archivo JSON."""

    try:
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(
                expedientes,
                archivo,
                ensure_ascii=False,
                indent=4
            )

        print("Expedientes guardados correctamente.")

    except OSError:
        print("Error al guardar los expedientes.")
