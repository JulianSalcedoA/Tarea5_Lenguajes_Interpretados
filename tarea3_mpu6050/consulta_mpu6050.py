"""Consulta segura de un mapa simplificado de registros del MPU6050."""

from typing import Dict, Optional, Tuple

REGISTRO_MPU = {
    "0x3b": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3d": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6b": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro(
    consulta: str,
) -> Optional[Tuple[str, Dict[str, object]]]:
    """Busca un registro por dirección hexadecimal o por nombre."""
    clave = consulta.strip().lower()
    if not clave:
        return None

    if clave in REGISTRO_MPU:
        return clave, REGISTRO_MPU[clave]

    for direccion, informacion in REGISTRO_MPU.items():
        nombre = str(informacion.get("register_name", "")).lower()
        if nombre == clave:
            return direccion, informacion

    return None


def ejecutar_consultas(limite: int = 5) -> None:
    """Permite hasta cinco consultas interactivas."""
    if limite <= 0:
        raise ValueError("El límite de consultas debe ser mayor que cero.")

    for intento in range(1, limite + 1):
        consulta = input(
            f"\nConsulta {intento}/{limite}. "
            "Ingrese dirección o nombre del registro: "
        )
        resultado = consultar_registro(consulta)

        if resultado is None:
            print("Error controlado: registro no encontrado.")
            continue

        direccion, datos = resultado
        print("\n--- Registro encontrado ---")
        print(f"Dirección: {direccion}")
        print(f"Nombre: {datos['register_name']}")
        print(f"Bit mask: {hex(int(datos['bit_mask']))}")
        print(f"Sampling rate: {datos['sampling_rate']}")

    print("\nFin del programa: se alcanzó el límite de consultas.")


if __name__ == "__main__":
    ejecutar_consultas()
