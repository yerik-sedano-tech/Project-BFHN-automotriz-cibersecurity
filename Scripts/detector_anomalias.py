#!/usr/bin/env python3
# Detector de Anomalias CAN - Proyect BFHN
# Yerik - 2026

import subprocess
from datetime import datetime

# Rangos normales del vehiculo
LIMITES = {
    "100": {"nombre": "RPM",         "min": 0,  "max": 6000},
    "200": {"nombre": "Velocidad",   "min": 0,  "max": 200},
    "300": {"nombre": "Temperatura", "min": 60, "max": 110},
}

alertas = 0
LOG_FILE = "/home/yerik/Proyectos/Notas/alertas.log"


def analizar(can_id, datos):
    global alertas
    if can_id not in LIMITES:
        return

    valor = int(datos[0], 16)
    info = LIMITES[can_id]
    hora = datetime.now().strftime("%H:%M:%S")

    if valor < info["min"] or valor > info["max"]:
        alertas += 1
        print(f"[{hora}] ALERTA #{alertas} - {info['nombre']}: {valor} FUERA DE RANGO")
        with open(LOG_FILE, "a") as log:
            log.write(f"[{hora}] ALERTA #{alertas} - {info['nombre']}: {valor} FUERA DE RANGO\n")
    else:
        print(f"[{hora}] OK - {info['nombre']}: {valor}")

print("=== DETECTOR DE ANOMALIAS BFHN ===")
print("Monitoreando red CAN... (Ctrl+C par detener)")
print("-" * 40)

proceso = subprocess.Popen(
    ["candump", "vcan0"],
    stdout=subprocess.PIPE,
    text=True
)

for linea in proceso.stdout:
    partes = linea.split()
    if len(partes) >= 4:
        can_id = partes[1]
        datos = partes[3:]
        analizar(can_id, datos)
