"""Pruebas unitarias básicas para los módulos integrados."""

import unittest

from tarea2_control_presion.control_presion import simular_control_presion
from tarea3_mpu6050.consulta_mpu6050 import consultar_registro
from tarea4_filtrado_termico.filtrado_termico import (
    filtrar_ruido_termico_optimizado,
    filtrar_ruido_termico_original,
    generar_lecturas,
)


class PruebasProyecto(unittest.TestCase):
    def test_control_presion_realiza_hasta_diez_lecturas(self):
        historial = simular_control_presion()
        self.assertLessEqual(len(historial), 10)
        self.assertEqual(historial[0]["presion_bar"], 1.5)

    def test_control_presion_rechaza_limite_invalido(self):
        with self.assertRaises(ValueError):
            simular_control_presion(max_lecturas=0)

    def test_consulta_por_direccion(self):
        resultado = consultar_registro("0x3b")
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado[1]["register_name"], "ACCEL_XOUT_H")

    def test_consulta_por_nombre(self):
        resultado = consultar_registro("pwr_mgmt_1")
        self.assertEqual(resultado[0], "0x6b")

    def test_consulta_inexistente(self):
        self.assertIsNone(consultar_registro("0xffff"))

    def test_algoritmos_termicos_entregan_mismo_resultado(self):
        datos = generar_lecturas()
        original = filtrar_ruido_termico_original(datos)
        optimizado = filtrar_ruido_termico_optimizado(datos)
        self.assertEqual(len(original), 10000)
        self.assertEqual(original, optimizado)


if __name__ == "__main__":
    unittest.main()
