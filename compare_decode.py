
import cv2
import zxingcpp

def decode_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Image not found"

    results = zxingcpp.read_barcodes(image)

    if results:
        return results[0].text

    return "Not decoded"


original_result = decode_image("smartmed_gs1.png")
processed_result = decode_image("processed_gs1.png")

print("\n--- SmartMed DataMatrix Comparison ---")

print("Original image:")
print(original_result)

print("\nPreprocessed image:")
print(processed_result)

if original_result == processed_result:
    print("\nBoth images produced the same decoding result.")
else:
    print("\nThe decoding results are different.")
