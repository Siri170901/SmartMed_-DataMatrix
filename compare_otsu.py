
import cv2
import zxingcpp

for filename in ["smartmed_gs1.png", "processed_otsu.png"]:

    image = cv2.imread(filename)
    results = zxingcpp.read_barcodes(image)

    print("\nImage:", filename)

    if results:
        print("Decoded:", results[0].text)
    else:
        print("Not decoded")
