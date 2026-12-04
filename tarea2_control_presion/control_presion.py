"""Simulación de dosificación de presión para una red de gas natural."""

from typing import Dict, List

PRESION_INICIAL_BAR = 1.5
LECTURAS_MAXIMAS = 10
LIMITE_CRITICO_BAR = 6.0
LIMITE_BAJO_BAR = 2.0
LIMITE_NOMINAL_BAR = 4.5


def simular_control_presion(
    presion_inicial: float = PRESION_INICIAL_BAR,
    max_lecturas: int = LECTURAS_MAXIMAS,
) -> List[Dict[str, object]]:
    """Simula el control y devuelve el registro de cada lectura."""
    if max_lecturas <= 0:
        raise ValueError("max_lecturas debe ser mayor que cero.")
    if presion_inicial < 0:
        raise ValueError("La presión inicial no puede ser negativa.")

    presion = float(presion_inicial)
    historial = []

    for lectura in range(1, max_lecturas + 1):
        registro: Dict[str, object] = {
            "lectura": lectura,
            "presion_bar": round(presion, 2),
            "accion": "",
        }

        if presion >= LIMITE_CRITICO_BAR:
            registro["accion"] = "CRITICO: abortar operación"
            historial.append(registro)
            break
        if presion < LIMITE_BAJO_BAR:
            registro["accion"] = "Inyectando presión a la red"
            presion += 0.5
        elif presion <= LIMITE_NOMINAL_BAR:
            registro["accion"] = "Flujo nominal estabilizado"
            presion += 0.1
        else:
            registro["accion"] = "Purga de emergencia abierta"
            presion -= 0.8

        historial.append(registro)

    return historial


def mostrar_resultados(historial: List[Dict[str, object]]) -> None:
    """Imprime en consola el historial de la simulación."""
    for registro in historial:
        print(
            f"Lectura {registro['lectura']}: "
            f"{registro['presion_bar']:.2f} bar"
        )
        print(f"Acción: {registro['accion']}")
    print("\nFin del monitoreo.")


if __name__ == "__main__":
    mostrar_resultados(simular_control_presion())
