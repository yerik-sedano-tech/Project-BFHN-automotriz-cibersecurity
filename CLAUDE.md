# CLAUDE.md — Project BFHN: CAN Bus Security Monitor

## Descripción
Sistema de monitoreo y detección de anomalías para redes CAN automotrices.
Proyecto de investigación en ciberseguridad automotriz.

**Autor:** Yerik | Lima, Perú | 2026  
**Plataforma:** Linux (Lubuntu 24.04)  
**Estado:** Fase 1 completada — Fase 2 en desarrollo

---

## Estructura del proyecto

```
Project-BFHN-automotriz-cibersecurity/
├── Scripts/
│   ├── simulator_auto.sh        # Simula tráfico CAN normal (RPM, Vel, Temp)
│   ├── lector_can.py            # Lee e interpreta bytes CAN hex → valores legibles
│   ├── detector_anomalias.py    # Detecta valores fuera de rango, escribe alertas.log
│   ├── simulador_ataques.sh     # [Fase 2] Simula ataques: flooding, replay, fuzzing
│   └── detector_avanzado.py     # [Fase 2] Detección por frecuencia, replay y entropía
└── Notas/
    └── alertas.log              # Registro de alertas con timestamp
```

## IDs CAN monitoreados

| CAN ID | Señal       | Rango normal |
|--------|-------------|--------------|
| 0x100  | RPM         | 0 – 6000     |
| 0x200  | Velocidad   | 0 – 200 km/h |
| 0x300  | Temperatura | 60 – 110 °C  |

---

## Comandos principales

### Levantar red CAN virtual
```bash
sudo modprobe vcan
sudo ip link add dev vcan0 type vcan
sudo ip link set up vcan0
```

### Correr simulador de tráfico normal
```bash
sudo ./Scripts/simulator_auto.sh
```

### Leer e interpretar tráfico CAN
```bash
python3 Scripts/lector_can.py
```

### Correr detector de anomalías (Fase 1)
```bash
python3 Scripts/detector_anomalias.py
```

### Correr detector avanzado (Fase 2)
```bash
python3 Scripts/detector_avanzado.py
```

### Simular ataques CAN (Fase 2)
```bash
sudo ./Scripts/simulador_ataques.sh [flooding|replay|fuzzing]
```

### Ver alertas en tiempo real
```bash
tail -f Notas/alertas.log
```

---

## Convenciones de código

- **Python 3**, sin dependencias externas (solo `subprocess`, `datetime`, `collections`, `time`)
- Comunicación con el bus CAN via `candump`/`cansend` de `can-utils`
- Los datos CAN llegan como string hex; el byte de interés es siempre `datos[0]`
- Logs en `Notas/alertas.log` con formato: `[HH:MM:SS] ALERTA #N - SEÑAL: valor FUERA DE RANGO`
- Scripts Bash con `#!/bin/bash` y comentarios de sección

---

## Dependencias del sistema

```bash
sudo apt install can-utils python3
```

---

## Fases del proyecto

- **Fase 1** ✅ — Simulación CAN virtual, lector de datos, detector por rangos, logging básico
- **Fase 2** ✅ — Simulación de ataques (flooding, replay, fuzzing), detección avanzada por frecuencia y patrones
