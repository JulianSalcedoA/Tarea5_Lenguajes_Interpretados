
"""Menú principal del proyecto integrado de Lenguajes Interpretados."""

from tarea2_control_presion.control_presion import (
    mostrar_resultados,
    simular_control_presion,
)

from tarea3_mpu6050.consulta_mpu6050 import (
    ejecutar_consultas,
)

from tarea4_filtrado_termico.filtrado_termico import (
    filtrar_ruido_termico_optimizado,
    generar_lecturas,
)


def menu_principal() -> None:
    """Ejecuta el menú de acceso a los tres módulos."""

    while True:
        print("\n=== SISTEMA INTEGRADO DE AUTOMATIZACIÓN ===")
        print("1. Simulación de control de presión")
        print("2. Consulta de registros MPU6050")
        print("3. Filtrado térmico PT100")
        print("0. Salir")

        opcion = input("Seleccione una opción: ").strip()
        print(f"DEBUG: Opción recibida = {opcion!r}")

        # OPCIÓN 1: CONTROL DE PRESIÓN
        if opcion == "1":
            print("\nDEBUG 1: Opción 1 detectada.")

            try:
                print("DEBUG 2: Iniciando simulación...")

                historial = simular_control_presion()

                print("DEBUG 3: Simulación ejecutada.")
                print(f"DEBUG 4: Datos recibidos: {historial}")

                mostrar_resultados(historial)

                print("DEBUG 5: Resultados mostrados.")

            except Exception as error:
                print(f"ERROR EN EL MÓDULO DE PRESIÓN: {error}")

        # OPCIÓN 2: CONSULTA MPU6050
        elif opcion == "2":
            print("\nIniciando consulta de registros MPU6050...")

            try:
                ejecutar_consultas()

            except Exception as error:
                print(f"ERROR EN EL MÓDULO MPU6050: {error}")

        # OPCIÓN 3: FILTRADO TÉRMICO
        elif opcion == "3":
            print("\nIniciando filtrado térmico PT100...")

            try:
                lecturas = generar_lecturas()

                print(f"Lecturas generadas: {len(lecturas)}")

                filtradas = filtrar_ruido_termico_optimizado(lecturas)

                print(f"Lecturas procesadas: {len(filtradas)}")

                if filtradas:
                    print(
                        f"Promedio acumulado final: "
                        f"{filtradas[-1]:.2f} °C"
                    )
                else:
                    print("No se generaron resultados del filtrado.")

            except Exception as error:
                print(f"ERROR EN EL MÓDULO TÉRMICO: {error}")

        # SALIR DEL SISTEMA
        elif opcion == "0":
            print("\nCierre del sistema.")
            break

        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
