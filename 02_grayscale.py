import cv2

img = cv2.imread("image.png")

if img is None:
    print("Gambar gagal dimuat, cek lagi path/nama filenya")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    print("Ukuran asli      :", img.shape)  
    print("Ukuran grayscale :", gray.shape)  

    cv2.imshow("Asli", img)
    cv2.imshow("Grayscale", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("gambar_gray.png", gray)
