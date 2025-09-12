from invoice2data import extract_data
import glob
import csv

files = glob.glob("invoices/*.pdf")

with open("output.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["issuer","invoice_no","Contact No","date","amount"])
    writer.writeheader()
    for file in files:
        data = extract_data(file)
        if data:
            writer.writerow({k: data.get(k) for k in writer.fieldnames})

print("Extraction complete! Check output.csv")
