import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera tidak dapat dibuka")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal membaca frame dari kamera")
        break

    cv2.putText(
        frame,
        "Tekan 'q' untuk keluar, 's' untuk simpan",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2,
    )

    cv2.imshow("Kamera", frame)

    key = cv2.waitKey(1) & 0xFF

    # simpen foto
    if key == ord('s'):
        if cv2.imwrite("hasil_capture.png", frame):
            print("Gambar berhasil disimpan!")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
