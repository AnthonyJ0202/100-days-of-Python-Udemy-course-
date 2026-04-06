import fitz  # PyMuPDF for PDF processing
import re
import pandas as pd

# --- Settings & File Paths ---
pdf_path = r"C:\Users\Felix\OneDrive\Desktop\Restaurant\receipt.pdf"

# --- Step 1: Extract and Filter PDF Text ---
# Open the PDF and extract text from every page
doc = fitz.open(pdf_path)
extracted_text = ""
for page in doc:
    extracted_text += page.get_text()

# Split the extracted text into individual lines
lines = extracted_text.splitlines()

# List of keywords/phrases that we want to ignore (they clutter our data)
unwanted_keywords = [
    "Receipt from",
    "1 message",
    "recopos@",
    "Tue,",
    "To:",
    "Struk transaksi harian",
    "Operator：",
    "Waktu tutup",
    "Waktu cetak struk",
    "Felix Siswanto <felixadrian992@gmail.com>",
    "[Quoted text hidden]",
    "Deteil pendapatan",
    "Pemasukan penjualan",
    "Sumber pesanan",
    "Statistik menu per-kategori",
    "Statistik paket",
    "Statistik retur",
    "Statistik rata-rata",
    "Total",
    "Layanan ini disediakan oleh RecoPos, website resmi",
]

# Regex pattern to filter out URLs
link_pattern = re.compile(r'(https?://\S+|www\.\S+)')


def should_exclude(line):
    """Return True if the line should be filtered out."""
    for keyword in unwanted_keywords:
        if keyword in line:
            return True
    if re.search(link_pattern, line):
        return True
    return False


# Filter out any lines that match our unwanted criteria
filtered_lines = [line for line in lines if not should_exclude(line)]

# Save the filtered lines for debugging purposes
pd.DataFrame(filtered_lines, columns=["Filtered Text"]).to_csv("filtered_receipt.csv", index=False, encoding="utf-8")
print("Filtered text exported to filtered_receipt.csv")

# --- Step 2: Triple Extraction ---
# We want to extract records that include a key line plus the next two lines.
# (For example: if the line contains a key identifier like "POS" or "QR", we capture the following two lines.)
triple_keys = [
    "POS",
    "Scan code order",
    "Pesan antar melalui scan",
    "QR",
    "RecoPos Order",
    "Pengambilan pesanan di toko",
    "Grab",
    "GURAMI",
    "KERAPU",
    "LAUK PANAS",
    "Sate",
    "LAUK DINGIN",
    "BRAISED",
    "TOPPING",
    "MINUMAN"
]

triple_records = []
i = 0
while i < len(filtered_lines):
    current_line = filtered_lines[i].strip()

    # Skip any line that includes "QRIS"
    if "QRIS" in current_line:
        i += 1
        continue

    # If the line contains "Tanggal", extract it as a separate record
    if "Tanggal" in current_line:
        triple_records.append((current_line, "", ""))
        i += 1
    # If the line contains one of our triple keys, extract it with the next two lines
    elif any(key in current_line for key in triple_keys):
        if i + 2 < len(filtered_lines):
            value1 = filtered_lines[i + 1].strip()
            value2 = filtered_lines[i + 2].strip()
            triple_records.append((current_line, value1, value2))
            i += 3
        else:
            # In case there are not enough lines remaining, capture what we have
            if i + 1 < len(filtered_lines):
                triple_records.append((current_line, filtered_lines[i + 1].strip(), ""))
                i += 2
            else:
                triple_records.append((current_line, "", ""))
                i += 1
    else:
        i += 1

# Save the triple extraction output
df_triple = pd.DataFrame(triple_records, columns=["Key", "Value1", "Value2"])
df_triple.to_csv("triple_extracted_data.csv", index=False, encoding="utf-8")
print("Triple extracted data written to triple_extracted_data.csv")

# --- Step 3: Double Extraction ---
# For some keys, we only need the line and its immediate next line.
double_keys = [
    "Tunai",
    "Kartu debit",
    "QRIS",
    "Jumlah pesanan Checkout",
    "Rata-rata pendapatan"
]

double_records = []
i = 0
while i < len(filtered_lines):
    current_line = filtered_lines[i].strip()

    # Skip lines with "QRIS"
    if "QRIS" in current_line:
        i += 1
        continue

    # If the line contains "Tanggal", extract it alone
    if "Tanggal" in current_line:
        double_records.append((current_line, ""))
        i += 1
    # If the line contains one of the double keys, extract it with the next line
    elif any(key in current_line for key in double_keys):
        if i + 1 < len(filtered_lines):
            value_line = filtered_lines[i + 1].strip()
            double_records.append((current_line, value_line))
            i += 2
        else:
            double_records.append((current_line, ""))
            i += 1
    else:
        i += 1

# Save the double extraction output
df_double = pd.DataFrame(double_records, columns=["Key", "Value"])
df_double.to_csv("double_extracted_data.csv", index=False, encoding="utf-8")
print("Double extracted data written to double_extracted_data.csv")