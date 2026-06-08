#!/usr/bin/env python3
# Detector Avanzado de Ataques CAN - Proyect BFHN - Fase 2
# Yerik - 2026
#
# Detecta: flooding, replay attack y fuzzing
# Uso: python3 Scripts/detector_avanzado.py

import subprocess
import time
import math
from collections import defaultdict, deque
from datetime import datetime

# ── Configuración ────────────────────────────────────────────────
LOG_FILE = "Notas/alertas.log"

# IDs CAN legítimos conocidos
IDS_CONOCIDOS = {"100", "200", "300"}

# Umbral de flooding: más de N mensajes en la ventana de tiempo
FLOODING_UMBRAL   = 50    # mensajes
FLOODING_VENTANA  = 1.0   # segundos

# Umbral de replay: mismo payload repetido más de N veces seguidas
REPLAY_UMBRAL = 8

# Umbral de entropía: un payload completamente aleatorio tiene entropía alta
# Un byte legítimo (ej. 0x0F) tiene entropía ≈ 0. Fuzzing genera ≈ 3.0+
FUZZING_ENTROPIA_MIN = 2.5

# ── Estado global ────────────────────────────────────────────────
ventana_mensajes = defaultdict(deque)   # {can_id: deque de timestamps}
historial_payload = defaultdict(list)   # {can_id: lista de últimos payloads}
alertas = 0

# ── Utilidades ───────────────────────────────────────────────────

def log_alerta(mensaje):
    global alertas
    alertas += 1
    hora = datetime.now().strftime("%H:%M:%S")
    linea = f"[{hora}] ALERTA #{alertas} - {mensaje}"
    print(f"\033[91m{linea}\033[0m")   # rojo en terminal
    with open(LOG_FILE, "a") as f:
        f.write(linea + "\n")

def log_ok(mensaje):
    hora = datetime.now().strftime("%H:%M:%S")
    print(f"[{hora}] OK - {mensaje}")

def entropia_shannon(bytes_hex):
    """Calcula entropía de Shannon de una lista de bytes hex."""
    if not bytes_hex:
        return 0.0
    valores = [int(b, 16) for b in bytes_hex]
    frecuencias = defaultdict(int)
    for v in valores:
        frecuencias[v] += 1
    total = len(valores)
    entropia = 0.0
    for count in frecuencias.values():
        p = count / total
        if p > 0:
            entropia -= p * math.log2(p)
    return entropia

# ── Detectores ───────────────────────────────────────────────────

def detectar_flooding(can_id, ahora):
    """Detecta si un ID está siendo inundado."""
    cola = ventana_mensajes[can_id]
    cola.append(ahora)
    # Descartar mensajes fuera de la ventana
    while cola and (ahora - cola[0]) > FLOODING_VENTANA:
        cola.popleft()
    if len(cola) > FLOODING_UMBRAL:
        log_alerta(f"FLOODING en ID {can_id} | {len(cola)} msg en {FLOODING_VENTANA}s")
        cola.clear()
        return True
    return False

def detectar_replay(can_id, payload_raw):
    """Detecta repetición del mismo payload exacto."""
    historial = historial_payload[can_id]
    historial.append(payload_raw)
    if len(historial) > REPLAY_UMBRAL * 2:
        historial.pop(0)
    if len(historial) >= REPLAY_UMBRAL:
        ultimos = historial[-REPLAY_UMBRAL:]
        if len(set(ultimos)) == 1:
            log_alerta(f"REPLAY ATTACK en ID {can_id} | payload '{payload_raw}' repetido {REPLAY_UMBRAL}x")
            historial.clear()
            return True
    return False

def detectar_fuzzing(can_id, datos):
    """Detecta fuzzing por entropía alta en IDs desconocidos o datos anómalos."""
    if can_id not in IDS_CONOCIDOS:
        entropia = entropia_shannon(datos)
        if entropia >= FUZZING_ENTROPIA_MIN:
            log_alerta(
                f"FUZZING en ID desconocido {can_id} | "
                f"payload={' '.join(datos)} | entropia={entropia:.2f}"
            )
            return True
    return False

# ── Parser de línea CAN ──────────────────────────────────────────

def procesar_linea(linea):
    """
    Formato candump: '  vcan0  100   [8]  0F 00 00 00 00 00 00 00'
    partes[0]=iface, partes[1]=id, partes[2]=dlc, partes[3:]=bytes
    """
    partes = linea.split()
    if len(partes) < 4:
        return

    can_id  = partes[1]
    datos   = partes[3:]
    payload_raw = "".join(datos)
    ahora   = time.time()

    detectar_flooding(can_id, ahora)
    detectar_replay(can_id, payload_raw)
    detectar_fuzzing(can_id, datos)

    if can_id in IDS_CONOCIDOS and not detectar_replay(can_id, payload_raw):
        # Mostrar valor decodificado para IDs conocidos
        valor = int(datos[0], 16)
        nombres = {"100": f"RPM={valor*100}", "200": f"Vel={valor}km/h", "300": f"Temp={valor}C"}
        log_ok(f"ID {can_id} | {nombres.get(can_id, str(valor))}")

# ── Main ─────────────────────────────────────────────────────────

print("╔══════════════════════════════════════════╗")
print("║  DETECTOR AVANZADO CAN - BFHN Fase 2     ║")
print("║  Detecta: Flooding | Replay | Fuzzing    ║")
print("╚══════════════════════════════════════════╝")
print(f"  Flooding umbral : {FLOODING_UMBRAL} msg/{FLOODING_VENTANA}s")
print(f"  Replay umbral   : {REPLAY_UMBRAL} repeticiones")
print(f"  Fuzzing entropía: >= {FUZZING_ENTROPIA_MIN}")
print("-" * 46)
print("Monitoreando vcan0... (Ctrl+C para detener)\n")

try:
    proceso = subprocess.Popen(
        ["candump", "-t", "a", "vcan0"],
        stdout=subprocess.PIPE,
        text=True
    )
    for linea in proceso.stdout:
        procesar_linea(linea)
except KeyboardInterrupt:
    print(f"\n[FIN] Sesión terminada. Total alertas: {alertas}")
    proceso.terminate()
