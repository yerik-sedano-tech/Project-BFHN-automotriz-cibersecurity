#!/bin/bash
# Simulador básico de red CAN - Proyect BFHN
# Yerik - 2026

echo "Iniciando red CAN virtual..."
sudo modprobe vcan
sudo ip link add dev vcan0 type vcan 2>/dev/null
sudo ip link set up vcan0

echo "Red activa. Enviando datos del vehículo..."

while true; do

cansend vcan0 100#0F00000000000000 # RPM
cansend vcan0 200#3C00000000000000 # Velocidad
cansend vcan0 300#5A00000000000000 # Temperatura
sleep 1
done
