# Notas técnicas para el artículo de sustentación

## 1. Propósito

El proyecto integra tres módulos desarrollados durante el curso: control simulado de presión, consulta de registros MPU6050 y filtrado de lecturas térmicas PT100. La integración se realiza mediante un menú de consola y funciones independientes que facilitan el mantenimiento, la reutilización del código y las pruebas.

## 2. Metodología

Para el desarrollo del proyecto se realizaron las siguientes actividades:

1. Recuperación de los algoritmos desarrollados en las actividades Tarea 2, Tarea 3 y Tarea 4.
2. Encapsulamiento de la lógica de cada actividad en funciones independientes.
3. Normalización de nombres, indentación y documentación siguiendo las recomendaciones de PEP 8.
4. Integración de los módulos mediante el archivo principal `main.py`.
5. Validación de entradas y comprobación de equivalencia funcional mediante pruebas.
6. Comparación del rendimiento de los algoritmos de filtrado térmico original y optimizado.
7. Registro de los resultados experimentales en un archivo CSV.

## 3. Resultados experimentales

La comparación de rendimiento se realizó utilizando 10.000 lecturas térmicas simuladas en el equipo empleado para el desarrollo del proyecto.

Se realizaron tres mediciones del algoritmo original y tres mediciones del optimizado. Para este último se ejecutaron 100 iteraciones por medición y se calculó el tiempo promedio por ejecución, con el propósito de obtener una medición más precisa.

Los resultados obtenidos fueron:

| Indicador | Resultado |
|---|---:|
| Lecturas procesadas | 10.000 |
| CPU medio original | 1.015625000 s |
| CPU medio optimizado | 0.000677083 s |
| Aceleración | 1500.00x |
| Reducción del tiempo de CPU | 99.93 % |

El algoritmo original utiliza dos ciclos anidados para calcular los promedios acumulados, lo que representa una complejidad temporal O(N²). Por otra parte, el algoritmo optimizado utiliza una suma acumulada y un solo recorrido de los datos, alcanzando una complejidad temporal O(N).

Los resultados muestran una mejora significativa en el rendimiento del procesamiento. La implementación optimizada consiguió reducir el tiempo de ejecución aproximadamente un 99.93 %, manteniendo la equivalencia funcional con el algoritmo original.

La verificación realizada confirmó que ambos algoritmos producen los mismos resultados para las lecturas procesadas.

Las mediciones individuales se almacenaron en el archivo `resultados/mediciones_cpu.csv` para facilitar su consulta y análisis posterior.

## 4. Consideraciones de Diseño Universal para el Aprendizaje (DUA)

La interfaz de consola utiliza opciones numeradas, mensajes textuales y unidades explícitas para facilitar la comprensión y navegación por las funcionalidades del sistema.

Para una aplicación industrial real se requerirían alternativas adicionales de visualización, alarmas multimodales, navegación accesible y validación con operarios con diversas necesidades.

## 5. Limitaciones

Las lecturas de temperatura y presión son simuladas. El proyecto no se conecta a sensores físicos, PLC ni actuadores.

El mapa de registros MPU6050 corresponde al modelo simplificado utilizado en la actividad académica.

Los resultados del benchmark corresponden al equipo y las condiciones de ejecución empleados durante esta prueba, por lo que pueden variar en otros computadores y entornos de ejecución.

## 6. Conclusión técnica

La integración de los tres módulos permitió consolidar las actividades desarrolladas durante el curso en una aplicación organizada y funcional.

La optimización del filtrado térmico demostró la importancia de seleccionar algoritmos eficientes para el procesamiento de datos. La reducción del tiempo de ejecución y la conservación de los resultados funcionales evidencian las ventajas de utilizar una estrategia de cálculo con menor complejidad computacional.
