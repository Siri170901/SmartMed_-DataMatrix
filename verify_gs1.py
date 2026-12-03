
import zxingcpp
from PIL import Image

image = Image.open("smartmed_gs1.png")

results = zxingcpp.read_barcodes(image)

if results:
    for result in results:
        print("Decoded data:", result.text)
        print("Format:", result.format)
else:
    print("GS1 DataMatrix could not be decoded.")
