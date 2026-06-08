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

## Fase 2 - Detección Avanzada de Ataques

### Nuevos scripts
- `Scripts/simulador_ataques.sh` — Simula 3 vectores de ataque CAN:
  - **Flooding**: inunda el bus con cientos de mensajes/segundo
  - **Replay**: inyecta un payload capturado repetidamente
  - **Fuzzing**: envía bytes aleatorios en IDs conocidos y desconocidos

- `Scripts/detector_avanzado.py` — Detecta ataques por:
  - Frecuencia de mensajes (ventana deslizante de 1s)
  - Repetición de payloads idénticos (replay)
  - Entropía de Shannon en IDs desconocidos (fuzzing)

### Uso Fase 2
```bash
# Terminal 1 - Detector avanzado
python3 Scripts/detector_avanzado.py

# Terminal 2 - Simular ataque específico
sudo ./Scripts/simulador_ataques.sh flooding
sudo ./Scripts/simulador_ataques.sh replay
sudo ./Scripts/simulador_ataques.sh fuzzing

# O los 3 en secuencia
sudo ./Scripts/simulador_ataques.sh
```

## Estado
Fase 2 completada - Detección avanzada de ataques CAN implementada
