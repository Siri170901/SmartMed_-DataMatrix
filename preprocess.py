
import cv2

# Load the generated GS1 DataMatrix
image = cv2.imread("smartmed_gs1.png")

if image is None:
    print("Error: Image not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply adaptive thresholding
processed = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

# Save processed image
cv2.imwrite("processed_gs1.png", processed)

print("Original image shape:", image.shape)
print("Preprocessing completed!")
print("Saved as processed_gs1.png")

