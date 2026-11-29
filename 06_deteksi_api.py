import cv2
import numpy as np

# Membuka kamera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera tidak dapat dibuka")
    exit()

# Rentang warna api dalam ruang warna HSV (merah - oranye - kuning terang)
lower_fire = np.array([0, 120, 190])
upper_fire = np.array([35, 255, 255])

kernel = np.ones((5, 5), np.uint8)
last_status = None

while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal membaca frame dari kamera")
        break

    # Blur untuk mengurangi noise lalu konversi ke HSV
    blur = cv2.GaussianBlur(frame, (15, 15), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

    # Buat mask untuk warna api dan bersihkan noise
    mask = cv2.inRange(hsv, lower_fire, upper_fire)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.dilate(mask, kernel, iterations=2)

    # Ambil hasil warna api saja
    result = cv2.bitwise_and(frame, frame, mask=mask)

    # Cari kontur area api
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    ada_api = False

    for cnt in contours:
        if cv2.contourArea(cnt) > 500:
            ada_api = True
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(
                frame,
                "API",
                (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2,
            )

    # Status deteksi
    if ada_api:
        status = "ADA API"
        warna_teks = (0, 0, 255)
    else:
        status = "TIDAK ADA API"
        warna_teks = (0, 255, 0)

    cv2.putText(
        frame,
        status,
        (10, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        warna_teks,
        2,
    )

    # Cetak ke terminal saat status berubah
    if status != last_status:
        print(status)
        last_status = status

    # Tampilkan 3 jendela sesuai demo
    cv2.imshow("Fire Detection Realtime", frame)
    cv2.imshow("Fire Mask", mask)
    cv2.imshow("Fire Detection Result", result)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
