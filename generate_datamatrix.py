
import treepoem

print("Treepoem imported successfully!")

barcode = treepoem.generate_barcode(
    barcode_type="datamatrix",
    data="SMARTMED-TEST-001"
)

barcode.convert("1").save("test_datamatrix.png")

print("DataMatrix generated successfully!")
