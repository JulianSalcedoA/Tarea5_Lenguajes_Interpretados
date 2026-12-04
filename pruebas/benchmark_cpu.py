"""Compara tiempo de CPU del filtrado original y optimizado."""

import csv
import statistics
import time
from pathlib import Path

from tarea4_filtrado_termico.filtrado_termico import (
    filtrar_ruido_termico_optimizado,
    filtrar_ruido_termico_original,
    generar_lecturas,
)


def medir_cpu(funcion, datos, repeticiones=3):
    """Devuelve las mediciones de CPU en segundos."""
    mediciones = []
    for _ in range(repeticiones):
        inicio = time.process_time()
        funcion(datos)
        mediciones.append(time.process_time() - inicio)
    return mediciones


def main():
    datos = generar_lecturas()
    original = medir_cpu(filtrar_ruido_termico_original, datos)
    optimizado = medir_cpu(filtrar_ruido_termico_optimizado, datos)

    media_original = statistics.mean(original)
    media_optimizada = statistics.mean(optimizado)
    aceleracion = (
        media_original / media_optimizada
        if media_optimizada > 0
        else float("inf")
    )
    mejora = (
        (1 - media_optimizada / media_original) * 100
        if media_original > 0
        else 0.0
    )

    salida = Path(__file__).resolve().parents[1] / "resultados"
    salida.mkdir(exist_ok=True)
    archivo = salida / "mediciones_cpu.csv"

    with archivo.open("w", newline="", encoding="utf-8") as csvfile:
        escritor = csv.writer(csvfile)
        escritor.writerow(["algoritmo", "repeticion", "tiempo_cpu_segundos"])
        for nombre, valores in (
            ("original_O_N2", original),
            ("optimizado_O_N", optimizado),
        ):
            for numero, valor in enumerate(valores, start=1):
                escritor.writerow([nombre, numero, f"{valor:.9f}"])

    print(f"Lecturas: {len(datos)}")
    print(f"CPU medio original: {media_original:.6f} s")
    print(f"CPU medio optimizado: {media_optimizada:.6f} s")
    print(f"Aceleración: {aceleracion:.2f}x")
    print(f"Reducción de tiempo CPU: {mejora:.2f}%")
    print(f"Mediciones guardadas en: {archivo}")


if __name__ == "__main__":
    main()
