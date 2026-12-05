# Tarea 5 – Lenguajes Interpretados

**Curso:** Lenguajes Interpretados – Código 202037696  
**Proyecto:** Integración, normalización PEP 8 y validación de módulos Python.

## Objetivo

Integrar tres desarrollos previos en una aplicación de consola organizada:
1. Simulación de control de presión en una red de gas natural.
2. Consulta de un mapa simplificado de registros del sensor MPU6050.
3. Filtrado térmico de lecturas simuladas de un transductor PT100.

## Estructura

```text
Tarea5_Lenguajes_Interpretados/
├── main.py
├── tarea2_control_presion/
├── tarea3_mpu6050/
├── tarea4_filtrado_termico/
├── pruebas/
├── resultados/
└── informe/
```

## Requisitos

- Python 3.9 o superior.
- No se requieren dependencias externas.

## Ejecución

Desde la carpeta raíz:

```bash
python main.py
```

## Pruebas

```bash
python -m unittest discover -s pruebas -v
```

## Medición de tiempo de CPU

```bash
python -m pruebas.benchmark_cpu
```

El benchmark mide tiempo de CPU del proceso mediante `time.process_time_ns()`.
Realiza tres mediciones del algoritmo original y tres del optimizado; cada
medición optimizada agrupa 100 ejecuciones y calcula el promedio por ejecución
para mejorar la resolución de la medición. Los resultados se guardan en
`resultados/mediciones_cpu.csv`. Ejecútelo en el computador que se utilizará
para la evidencia y conserve el CSV generado. No compare directamente estos
tiempos de CPU con los 3,44 s de `%%timeit` reportados en la Tarea 4, porque
esa medición fue de tiempo transcurrido en Google Colab y bajo otro entorno.

## Criterios técnicos

- Indentación de cuatro espacios.
- Identificadores en `snake_case` y constantes en mayúsculas.
- Docstrings en módulos y funciones.
- Separación entre lógica y presentación.
- Pruebas para entradas válidas, inválidas y equivalencia del filtrado.

## Alcance y limitaciones

Los módulos son simulaciones de software. No existe conexión con una red de
gas, un PLC ni un sensor físico. El diccionario MPU6050 conserva los campos
y valores del modelo simplificado de la actividad; las tasas y máscaras
deben validarse contra la documentación del fabricante antes de usarse en
un sistema real. El algoritmo térmico calcula promedio acumulado, no un
promedio móvil de ventana fija.

## Trazabilidad

Los commits deben realizarse desde la cuenta del estudiante y describir
cambios reales. No se deben fabricar contribuciones ni capturas de pantalla.
