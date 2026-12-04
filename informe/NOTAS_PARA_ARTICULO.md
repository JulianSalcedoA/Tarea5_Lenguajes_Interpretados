# Notas técnicas para el artículo de sustentación

## Propósito

El proyecto integra tres módulos desarrollados durante el curso: control
simulado de presión, consulta de registros MPU6050 y filtrado de lecturas
térmicas PT100. La integración se realiza mediante un menú de consola y
funciones independientes para facilitar mantenimiento y pruebas.

## Metodología

1. Recuperar los algoritmos de los informes de Tarea 2, Tarea 3 y Tarea 4.
2. Encapsular la lógica de cada actividad en funciones.
3. Normalizar nombres, indentación y documentación conforme a PEP 8.
4. Integrar los módulos en `main.py`.
5. Validar entradas y equivalencia funcional con pruebas unitarias.
6. Comparar el tiempo de CPU de los algoritmos térmicos original y optimizado.

## Resultados que deben completarse

Ejecutar `python pruebas/benchmark_cpu.py` en el equipo utilizado y copiar
aquí las medias de CPU, aceleración y reducción porcentual impresas por el
programa. No reemplazar estas mediciones por estimaciones ni por cifras de
otra máquina.

La Tarea 4 reportó previamente una medición de 3,44 s ± 604 ms para el
algoritmo original en Google Colab, con `%%timeit -n 1 -r 3`. Esa cifra es
un antecedente experimental del informe anterior, no una medición directa
de este nuevo entorno. La comparación válida debe realizarse ejecutando
ambas implementaciones bajo las mismas condiciones.

## Consideraciones DUA

La interfaz de consola utiliza opciones numeradas, mensajes textuales y
unidades explícitas para facilitar la comprensión. Para una aplicación
industrial real se requerirían alternativas adicionales de visualización,
alarmas multimodales, navegación accesible y validación con operarios con
diversas necesidades.

## Limitaciones

Las lecturas de temperatura y presión son simuladas. El proyecto no se
conecta a sensores físicos, PLC ni actuadores. El mapa de registros MPU6050
es el modelo simplificado utilizado en la actividad académica.
