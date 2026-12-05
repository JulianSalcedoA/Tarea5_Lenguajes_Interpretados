"""Compara el tiempo de CPU del filtrado original y optimizado."""

import csv
import statistics
import time
from pathlib import Path

from tarea4_filtrado_termico.filtrado_termico import (
    filtrar_ruido_termico_optimizado,
    filtrar_ruido_termico_original,
    generar_lecturas,
)


def medir_cpu(funcion, datos, repeticiones=3, ejecuciones=1):
    """Mide el tiempo promedio de CPU por ejecución."""

    mediciones = []

    # Calentamiento previo
    funcion(datos)

    for _ in range(repeticiones):
        inicio = time.process_time_ns()

        for _ in range(ejecuciones):
            funcion(datos)

        fin = time.process_time_ns()

        tiempo = (fin - inicio) / 1_000_000_000
        mediciones.append(tiempo / ejecuciones)

    return mediciones


def main():
    # Generar las 10.000 lecturas
    datos = generar_lecturas()

    # Medir algoritmo original
    original = medir_cpu(
        filtrar_ruido_termico_original,
        datos,
        repeticiones=3,
        ejecuciones=1,
    )

    # Medir algoritmo optimizado
    optimizado = medir_cpu(
        filtrar_ruido_termico_optimizado,
        datos,
        repeticiones=3,
        ejecuciones=100,
    )

    # Verificar equivalencia funcional
    resultado_original = filtrar_ruido_termico_original(datos)
    resultado_optimizado = filtrar_ruido_termico_optimizado(datos)

    if resultado_original != resultado_optimizado:
        raise ValueError(
            "Los resultados de los algoritmos no coinciden."
        )

    # Calcular promedios
    media_original = statistics.mean(original)
    media_optimizada = statistics.mean(optimizado)

    # Calcular aceleración
    aceleracion = (
        media_original / media_optimizada
        if media_optimizada > 0
        else float("inf")
    )

    # Calcular reducción porcentual
    mejora = (
        (1 - media_optimizada / media_original) * 100
        if media_original > 0
        else 0.0
    )

    # Crear carpeta y archivo CSV
    salida = Path(__file__).resolve().parents[1] / "resultados"
    salida.mkdir(exist_ok=True)

    archivo = salida / "mediciones_cpu.csv"

    with archivo.open(
        "w", newline="", encoding="utf-8"
    ) as csvfile:

        escritor = csv.writer(csvfile)

        escritor.writerow([
            "algoritmo",
            "repeticion",
            "tiempo_cpu_segundos",
        ])

        for nombre, valores in (
            ("original_O_N2", original),
            ("optimizado_O_N", optimizado),
        ):
            for numero, valor in enumerate(valores, start=1):
                escritor.writerow([
                    nombre,
                    numero,
                    f"{valor:.9f}",
                ])

    # Mostrar resultados
    print("\n=== BENCHMARK DE FILTRADO TERMICO ===")
    print(f"Lecturas procesadas: {len(datos)}")
    print(f"Repeticiones originales: {len(original)}")
    print(f"Repeticiones optimizadas: {len(optimizado)}")
    print(f"CPU medio original: {media_original:.9f} s")
    print(f"CPU medio optimizado: {media_optimizada:.9f} s")
    print(f"Aceleracion: {aceleracion:.2f}x")
    print(f"Reduccion de tiempo CPU: {mejora:.2f}%")
    print(f"Mediciones guardadas en: {archivo}")

    print("\nVerificacion funcional: CORRECTA")


if __name__ == "__main__":
    main()
