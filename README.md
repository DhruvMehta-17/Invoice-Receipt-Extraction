# Invoice-Receipt-Extraction

## 📌 Overview

**Invoice-Receipt-Extraction** is a Python-based tool that automatically extracts key information (invoice number, date, total amount, vendor name, line items, etc.) from **PDF invoices and receipts**.

The goal of this project is to help businesses and analysts **save time, reduce manual entry errors, and structure unorganized documents into clean data formats** (CSV, JSON, XML).

---

## 🔑 Key Features

* 📄 Extracts text from PDFs using multiple methods (`pdfminer`, `pdfplumber`, `tesseract OCR`, `Google Vision`).
* 🎯 Custom **template-based extraction** (YAML/JSON) to handle different invoice/receipt formats.
* 📊 Supports **detailed line-item extraction** (e.g., products, quantity, price).
* 📂 Exports data into **CSV, JSON, or XML** for easy analysis.
* 🛠 Works both as a **command-line tool** and as a **Python library**.

---

## ⚙️ How It Works

1. **Read the PDF/Receipt** – Extract text using PDF parsers or OCR.
2. **Apply Templates** – Use regex patterns defined in YAML/JSON templates to capture fields.
3. **Generate Structured Data** – Save results in CSV, JSON, or XML format.

---

## 🚀 Usage

### 1. Command Line

```bash
# Extract data from a single invoice
invoice-receipt-extraction invoice.pdf  

# Process multiple files and save results as CSV
invoice-receipt-extraction --output-format csv invoices/*.pdf  

# Use your own template folder
invoice-receipt-extraction --template-folder my-templates invoice.pdf
```

### 2. As a Python Library

```python
from invoice_receipt_extraction import extract_data
from invoice_receipt_extraction.extract.loader import read_templates

templates = read_templates("my-templates/")
result = extract_data("sample_invoice.pdf", templates=templates)

print(result)
```

---

## 🧾 Example Output

```python
{
  "invoice_number": "INV-2025-001",
  "date": "2025-09-12",
  "vendor": "ABC Supplies",
  "amount": 1200.50,
  "currency": "USD",
  "lines": [
    {"description": "Laptop", "qty": 1, "price": 1000.00},
    {"description": "Warranty", "qty": 1, "price": 200.50}
  ]
}
```

---

## 📂 Template Example

```yaml
issuer: ABC Supplies
keywords:
  - "ABC Supplies"
fields:
  invoice_number: "Invoice Number:\s*(\w+)"
  date: "Date:\s*([0-9]{2}/[0-9]{2}/[0-9]{4})"
  amount: "Total:\s*\$([0-9]+\.[0-9]{2})"
options:
  currency: USD
lines:
  start: "Description"
  end: "Subtotal"
  line: "^(?P<description>.+)\s+(?P<qty>\d+)\s+\$(?P<price>\d+\.\d+)"
```

---

## 📊 Why This Project is Useful

* Automates repetitive **data entry** work.
* Standardizes **different invoice formats** into a single structure.
* Helps businesses in **accounting, auditing, and reporting**.
* Can be extended to other **business documents** like purchase orders and receipts.

---


