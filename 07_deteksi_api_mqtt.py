import time
import cv2
import numpy as np
import paho.mqtt.client as mqtt

# Konfigurasi MQTT (samakan dengan sketch.ino di Wokwi)
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_TOPIC = "upipwk/burhan/api"

# Ambang batas luas piksel api & jeda aman agar tidak berkedip
FIRE_AREA_THRESHOLD = 1500
SAFE_DELAY_SEC = 1.5

# Inisialisasi MQTT Client (kompatibel paho-mqtt v1 & v2)
if hasattr(mqtt, "CallbackAPIVersion"):
    mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
else:
    mqtt_client = mqtt.Client()

print(f"Menghubungkan ke MQTT broker {MQTT_BROKER}:{MQTT_PORT}...")
mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
mqtt_client.loop_start()
print(f"Terhubung! Publish ke topik: {MQTT_TOPIC}")

# Membuka kamera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Kamera tidak dapat dibuka")
    mqtt_client.loop_stop()
    mqtt_client.disconnect()
    exit()

# Rentang warna api dalam HSV
lower_fire = np.array([0, 120, 190])
upper_fire = np.array([35, 255, 255])
kernel = np.ones((5, 5), np.uint8)

status_api = False
last_fire_time = 0.0
last_published = None

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Gagal membaca frame dari kamera")
            break

        blur = cv2.GaussianBlur(frame, (15, 15), 0)
        hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

        mask = cv2.inRange(hsv, lower_fire, upper_fire)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        luas_api = int(sum(cv2.contourArea(cnt) for cnt in contours if cv2.contourArea(cnt) > 100))

        now = time.time()
        if luas_api >= FIRE_AREA_THRESHOLD:
            status_api = True
            last_fire_time = now
        elif status_api and (now - last_fire_time) >= SAFE_DELAY_SEC:
            status_api = False

        if status_api:
            teks = f"API TERDETEKSI (luas: {luas_api})"
            warna = (0, 0, 255)
            payload = "ON"
        else:
            teks = f"Aman (luas: {luas_api})"
            warna = (0, 255, 0)
            payload = "OFF"

        # Publish ke MQTT hanya saat status berubah
        if payload != last_published:
            mqtt_client.publish(MQTT_TOPIC, payload)
            print(f"MQTT -> {MQTT_TOPIC}: {payload}")
            last_published = payload

        cv2.putText(frame, teks, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.9, warna, 2)
        cv2.imshow("CCTV - Deteksi Api", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
    mqtt_client.loop_stop()
    mqtt_client.disconnect()
