
# MESA DE PARTES DIGITAL

from datetime import datetime


def ordenar_expedientes_por_fecha(expedientes):
    """Ordena los expedientes desde el más antiguo hasta el más reciente."""

    # Verificar si existen expedientes
    if not expedientes:
        print("No existen expedientes registrados.")
        return

    # Verificar que los códigos sean únicos
    if not verificar_codigos_unicos(expedientes):
        return

    # Guardar una copia de los registros originales
    expedientes_originales = [expediente.copy() for expediente in expedientes]

    # Ordenar las fechas correctamente
    expedientes_ordenados = sorted(
        expedientes,
        key=lambda expediente: datetime.strptime(
            expediente["fecha_ingreso"], "%d/%m/%Y"
        )
    )

    # Verificar que los registros originales no hayan cambiado
    if expedientes == expedientes_originales:
        print("Los registros originales se mantienen sin cambios.")

    # Mostrar los expedientes ordenados
    print("\n--- EXPEDIENTES ORDENADOS POR FECHA ---")

    for expediente in expedientes_ordenados:
        print("-----------------------------")
        print("Código:", expediente["codigo"])
        print("Nombre:", expediente["nombre"])
        print("DNI:", expediente["dni"])
        print("Asunto:", expediente["asunto"])
        print("Estado:", expediente["estado"])
        print("Fecha de ingreso:", expediente["fecha_ingreso"])
        print("hora de ingreso:", expediente["hora_ingreso"])

    return expedientes_ordenados


def verificar_codigos_unicos(expedientes):
    """Comprueba que no existan códigos repetidos."""

    codigos = []

    for expediente in expedientes:
        codigo = expediente["codigo"]

        if codigo in codigos:
            print("Error: existen códigos duplicados.")
            return False

        codigos.append(codigo)

    print("Todos los códigos son únicos.")
    return True

