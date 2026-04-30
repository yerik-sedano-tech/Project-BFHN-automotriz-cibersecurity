#!/usr/bin/env python3
# Lector CAN - Proyect BFHN
# Yerik - 2026

import subprocess
import sys

def interpretar(can_id, datos):
    valor = int(datos[0], 16)

    if can_id == "100":
        rpm = valor * 100
        print(f"RPM del motor: {rpm} rpm")

    elif can_id == "200":
        velocidad = valor
        print(f"Velocidad: {velocidad} km/h")

    elif can_id == "300":
        temperatura = valor
        print(f"Temperatura motor: {temperatura} C")

print("Escuchando red CAN... (Ctrl+C para detener)")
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
        interpretar(can_id, datos)

