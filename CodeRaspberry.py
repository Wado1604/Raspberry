import serial
import time
import firebase_admin
from firebase_admin import credentials, db
from datetime import datetime

# -----------------------------
# CONFIGURACIÓN ARDUINO
# -----------------------------
PUERTO = "/dev/ttyACM0"   # cambia si es ttyUSB0
BAUDIOS = 9600

arduino = serial.Serial(PUERTO, BAUDIOS, timeout=1)
time.sleep(2)

# -----------------------------
# CONFIGURACIÓN FIREBASE
# -----------------------------
cred = credentials.Certificate("serviceAccountKey.json")

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred, {
        "databaseURL": "https://juego-cde95-default-rtdb.firebaseio.com/"
    })

ref = db.reference("puntajes")

# -----------------------------
# INICIO DEL JUEGO
# -----------------------------
nombre = input("Ingresa el nombre del jugador: ")

arduino.write(b"START\n")
print("🎮 Juego iniciado...")

puntos = 0

while True:
    if arduino.in_waiting:
        mensaje = arduino.readline().decode().strip()
        print("Arduino:", mensaje)

        if mensaje.startswith("PUNTO"):
            puntos += 1

        if mensaje == "FIN":
            break

# -----------------------------
# GUARDAR EN FIREBASE
# -----------------------------
ref.push({
    "nombre": nombre,
    "puntaje": int(puntos),
    "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
})

print("✅ Puntaje guardado en Firebase")
print("🎯 Puntaje final:", puntos)
