
import cv2

image = cv2.imread("smartmed_gs1.png")

if image is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Otsu thresholding
_, processed = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

cv2.imwrite("processed_otsu.png", processed)

print("Otsu preprocessing completed!")
print("Saved as processed_otsu.png")
