"""
contoh_numpy.py
Contoh-contoh komputasi numerik dengan NumPy
"""

import numpy as np

print("=" * 60)
print("CONTOH KOMPUTASI NUMERIK DENGAN NUMPY")
print("=" * 60)

# 1. Membuat array
print("\n1. MEMBUAT ARRAY")
print("-" * 40)

# Array dari list
data_list = [10.2, 11.1, 9.8, 10.5, 10.9]
data_np = np.array(data_list, dtype=np.float64)
print(f"Array dari list: {data_np}")
print(f"Tipe data: {data_np.dtype}")

# Array dengan fungsi khusus
a = np.arange(0, 10, 2)  # 0, 2, 4, 6, 8
b = np.linspace(0, 10, 5)  # 5 titik dari 0 sampai 10
zeros_arr = np.zeros((2, 3))  # Matriks 2x3
ones_arr = np.ones(5)  # Vektor 5 elemen

print(f"\narange(0, 10, 2): {a}")
print(f"linspace(0, 10, 5): {b}")
print(f"zeros((2, 3)):\n{zeros_arr}")
print(f"ones(5): {ones_arr}")

# 2. Operasi matematika
print("\n\n2. OPERASI MATEMATIKA (VEKTORISASI)")
print("-" * 40)

print(f"Array awal: {data_np}")
print(f"Dikali 10: {data_np * 10}")
print(f"Dibagi 2: {data_np / 2}")
print(f"Akar kuadrat: {np.sqrt(data_np)}")
print(f"Eksponensial: {np.exp(data_np)}")

# 3. Fungsi statistik
print("\n\n3. FUNGSI STATISTIK")
print("-" * 40)

print(f"Data: {data_np}")
print(f"Rata-rata: {np.mean(data_np):.2f}")
print(f"Median: {np.median(data_np):.2f}")
print(f"Standar deviasi: {np.std(data_np):.2f}")
print(f"Variansi: {np.var(data_np):.2f}")
print(f"Nilai minimum: {np.min(data_np)} (indeks: {np.argmin(data_np)})")
print(f"Nilai maksimum: {np.max(data_np)} (indeks: {np.argmax(data_np)})")

# 4. Array multidimensi
print("\n\n4. ARRAY MULTIDIMENSI")
print("-" * 40)

# Matriks 2D
matriks_data = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"Matriks 3x3:\n{matriks_data}")
print(f"Bentuk (shape): {matriks_data.shape}")
print(f"Dimensi: {matriks_data.ndim}")

# Slicing
print(f"\nSlicing:")
print(f"  Baris pertama: {matriks_data[0, :]}")
print(f"  Kolom terakhir: {matriks_data[:, -1]}")
print(f"  Sub-matriks 2x2: \n{matriks_data[:2, :2]}")

# 5. Boolean indexing
print("\n\n5. BOOLEAN INDEXING (FILTERING)")
print("-" * 40)

data = np.array([10, 15, 22, 8, 30, 12, 18, 25])
kondisi = data > 15
print(f"Data: {data}")
print(f"Kondisi (data > 15): {kondisi}")
print(f"Data yang memenuhi kondisi: {data[kondisi]}")

# 6. Aljabar linear
print("\n\n6. ALJABAR LINEAR")
print("-" * 40)

A = np.array([[2, 1], [1, 3]])
B = np.array([[5], [2]])

print(f"Matriks A:\n{A}")
print(f"Vektor B:\n{B}")

# Menyelesaikan sistem persamaan Ax = B
try:
    A_inv = np.linalg.inv(A)
    x = A_inv @ B  # atau np.dot(A_inv, B)
    
    print(f"\nInvers A:\n{A_inv}")
    print(f"\nSolusi x (Ax = B):\n{x}")
    
    # Verifikasi
    print(f"\nVerifikasi (A @ x):\n{A @ x}")
    print(f"Seharusnya sama dengan B:\n{B}")
    
except np.linalg.LinAlgError:
    print("Matriks tidak memiliki invers")

# Determinan
determinan = np.linalg.det(A)
print(f"\nDeterminan A: {determinan:.2f}")

print("\n" + "=" * 60)
print("CONTOH NUMPY SELESAI")
print("=" * 60)