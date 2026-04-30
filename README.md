# Proyect BFHN - CAN Bus Security Monitor

## Descripción

Sistema de monitoreo y detecciòn de anomalías para redes CAN automotrices.
Desarrollado como base para investigaciòn en ciberseguridad automotriz.

## Autor
Yerik | Lima, Perú | 2026

## Tecnologías
- Linux (Lubuntu 24.04)
- Python 3
- can-utils
- Bash scripting

## Estructura del proyecto
Proyect_BFHN/
|----Scripts/
|  |----simulator_auto.sh       # Simula tráfico CAN de un vehículo
|  |----lector_can.py           # Lee e interpreta daatos CAN
|  |----detector_anomalias.py   # Detecta valores fuera de rango
|----Notas/
|----alertas.log      #Registro de alertas detectadas

## Funcionalidades
- Simulaciòn de red CAN virtual (RPM, Velocidad, Temperatura)
- Interpretación de datos hexadecimales a valores legibles
- Detección de anomalías con alertas en tiempo real
- Registro de eventos con timestap

## Uso
1. Levantar red CAN virtual
2. Correr simulador: `sudo ./Scripts/simulator_auto.sh`
3. Correr detector: `python3 Scripts/detector_anomalias.py`

## Estado
En desarrollo activo - Fase 1 completada
