
import zxingcpp
from PIL import Image

image = Image.open("test_datamatrix.png")

results = zxingcpp.read_barcodes(image)

if results:
    for result in results:
        print("Decoded content:", result.text)
        print("Barcode format:", result.format)
else:
    print("No barcode detected.")
