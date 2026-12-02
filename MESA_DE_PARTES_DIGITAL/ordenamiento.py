
from datetime import datetime


def ordenar_expedientes_por_fecha(expedientes):
    """Ordena los expedientes desde el más antiguo hasta el más reciente."""

    # 1. Verificar si existen expedientes
    if not expedientes:
        print("No existen expedientes registrados.")
        return

    # 2. Verificar que los códigos sean únicos
    if not verificar_codigos_unicos(expedientes):
        return

    # 3. Ordenar los expedientes por fecha de ingreso
    try:
        expedientes_ordenados = sorted(
            expedientes,
            key=lambda expediente: datetime.strptime(
                expediente["fecha_ingreso"], "%d/%m/%Y"
            )
        )

    except (ValueError, KeyError, TypeError):
        print("Error: existe una fecha de ingreso inválida.")
        return

    # 4. Mostrar los expedientes ordenados
    print("\n--- EXPEDIENTES ORDENADOS POR FECHA ---")

    for expediente in expedientes_ordenados:
        print("-----------------------------")
        print("Código:", expediente["codigo"])
        print("Nombre:", expediente["nombre"])
        print("DNI:", expediente["dni"])
        print("Asunto:", expediente["asunto"])
        print("Estado:", expediente["estado"])
        print("Fecha de ingreso:", expediente["fecha_ingreso"])
        print("Hora de ingreso:", expediente["hora_ingreso"])

    # 5. Devolver la lista ordenada
    return expedientes_ordenados


def verificar_codigos_unicos(expedientes):
    """Comprueba que no existan códigos repetidos."""

    codigos = set()

    for expediente in expedientes:
        codigo = expediente["codigo"]

        if codigo in codigos:
            print("Error: existen códigos duplicados.")
            return False

        codigos.add(codigo)

    print("Todos los códigos son únicos.")
    return True

