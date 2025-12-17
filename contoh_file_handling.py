"""
contoh_file_handling.py
Contoh-contoh file handling di Python
"""

print("=" * 60)
print("CONTOH FILE HANDLING DI PYTHON")
print("=" * 60)

# Contoh 1: Membaca file
print("\n1. MEMBACA FILE")
print("-" * 40)

# Membuat file contoh terlebih dahulu
with open('contoh_data.txt', 'w') as file:
    file.write("Data Pengukuran Graviti\n")
    file.write("Stasiun A: 980.12 mGal\n")
    file.write("Stasiun B: 979.85 mGal\n")
    file.write("Stasiun C: 980.01 mGal\n")
    file.write("Stasiun D: 979.92 mGal\n")

print("✓ File 'contoh_data.txt' berhasil dibuat")

# Membaca seluruh isi file
try:
    with open('contoh_data.txt', 'r') as file:
        konten = file.read()
        print("\nIsi file lengkap:")
        print(konten)
except FileNotFoundError:
    print("Error: File tidak ditemukan!")

# Membaca per baris
print("\nMembaca per baris:")
try:
    with open('contoh_data.txt', 'r') as file:
        baris_demi_baris = file.readlines()
        for i, baris in enumerate(baris_demi_baris):
            print(f"Baris {i+1}: {baris.strip()}")
except FileNotFoundError:
    print("Error: File tidak ditemukan!")

# Contoh 2: Menulis dan Append file
print("\n\n2. MENULIS DAN APPEND FILE")
print("-" * 40)

# Mode 'w' (write) - overwrite
with open('output_laporan.txt', 'w') as file:
    file.write("LAPORAN ANALISIS DATA\n")
    file.write("=" * 30 + "\n\n")
    file.write("Ini adalah hasil analisis data pertama.\n")
    file.write(f"Tanggal: {pd.Timestamp.now().strftime('%Y-%m-%d')}\n")

print("✓ File 'output_laporan.txt' berhasil dibuat (mode write)")

# Mode 'a' (append) - tambah di akhir
with open('output_laporan.txt', 'a') as file:
    file.write("\nAnalisis tambahan:\n")
    file.write("- Data menunjukkan tren positif.\n")
    file.write("- Korelasi antara parameter cukup kuat.\n")

print("✓ Konten berhasil ditambahkan ke file (mode append)")

# Membaca hasil
print("\nIsi file setelah write dan append:")
try:
    with open('output_laporan.txt', 'r') as file:
        print(file.read())
except FileNotFoundError:
    print("Error: File tidak ditemukan!")

print("\n" + "=" * 60)
print("CONTOH FILE HANDLING SELESAI")
print("=" * 60)