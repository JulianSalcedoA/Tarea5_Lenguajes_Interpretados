"""Filtrado térmico mediante promedio acumulado de lecturas simuladas."""

from typing import Iterable, List

TEMPERATURAS_BASE = [110.5, 112.3, 115.8, 111.2, 118.4]
REPETICIONES = 2000


def generar_lecturas() -> List[float]:
    """Genera las 10 000 lecturas simuladas utilizadas en la actividad."""
    return TEMPERATURAS_BASE * REPETICIONES


def filtrar_ruido_termico_original(
    temperaturas: Iterable[float],
) -> List[float]:
    """Implementa el algoritmo de doble ciclo para comparación."""
    datos = list(temperaturas)
    temperaturas_filtradas = []

    for indice in range(len(datos)):
        suma_temporal = 0.0
        for posicion in range(indice + 1):
            suma_temporal += datos[posicion]
        temperaturas_filtradas.append(
            suma_temporal / (indice + 1)
        )

    return temperaturas_filtradas


def filtrar_ruido_termico_optimizado(
    temperaturas: Iterable[float],
) -> List[float]:
    """Calcula el promedio acumulado en una sola pasada, O(N)."""
    temperaturas_filtradas = []
    suma_acumulada = 0.0

    for indice, temperatura in enumerate(temperaturas):
        suma_acumulada += temperatura
        promedio = suma_acumulada / (indice + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


if __name__ == "__main__":
    lecturas = generar_lecturas()
    filtradas = filtrar_ruido_termico_optimizado(lecturas)
    print(f"Lecturas procesadas: {len(lecturas)}")
    print(f"Primer promedio acumulado: {filtradas[0]:.2f} °C")
    print(f"Promedio acumulado final: {filtradas[-1]:.2f} °C")
