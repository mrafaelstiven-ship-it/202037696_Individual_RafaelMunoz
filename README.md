# Proyecto individual — Tarea 5

Curso **Lenguajes Interpretados (202037696)** — Ingeniería Electrónica, UNAD.

Este repositorio organiza como módulos independientes tres ejercicios académicos previos:

- `battery_control.py`: lógica simulada de decisión para el banco de baterías del escenario INA219.
- `mpu6050_registers.py`: consulta de un diccionario de registros del MPU6050.
- `inverter_frequency.py`: validación de frecuencias del inversor solar.

Los módulos son simulaciones de software y no controlan hardware real. El INA219 mide buses de 0 a 26 V; por ello, los umbrales de 27,5 V y 30 V del escenario no pueden medirse directamente con ese sensor sin una etapa de medición adecuada.

## Ejecución

Ejecuta `python main.py` para usar el menú de demostración. También puedes ejecutar cada módulo directamente.

## Rendimiento reportado en la Tarea 4

Para 800 lecturas, la versión recursiva corregida registró 240 µs y la versión iterativa 45,7 µs. La reducción calculada es aproximadamente 80,96 %. Son mediciones de Colab con datos simulados; no demuestran tiempos deterministas en una planta real.
