
import treepoem

# Synthetic SmartMed test data
gs1_data = (
    "(01)09521234543213"
    "(17)270830"
    "(10)SM-BATCH-001"
)

print("Generating GS1 DataMatrix...")

barcode = treepoem.generate_barcode(
    barcode_type="gs1datamatrix",
    data=gs1_data
)

barcode.convert("1").save("smartmed_gs1.png")

print("GS1 DataMatrix generated successfully!")
print("Saved as smartmed_gs1.png")
