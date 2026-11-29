import cv2

print(cv2.__version__)

img = cv2.imread("image.png")

cv2.imshow("Gambar Asli", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
