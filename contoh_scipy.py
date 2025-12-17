"""
contoh_scipy.py
Contoh-contoh komputasi saintifik dengan SciPy
"""

import numpy as np
from scipy.interpolate import griddata
from scipy import signal
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

print("=" * 60)
print("CONTOH KOMPUTASI SAINTIFIK DENGAN SCIPY")
print("=" * 60)

# 1. Interpolasi data
print("\n1. INTERPOLASI DATA DENGAN griddata")
print("-" * 40)

# Data sampel (titik tidak beraturan)
points = np.array([[0, 0], [1, 5], [5, 4], [3, 0], [2, 3]])
values = np.array([5.0, 4.5, 8.2, 6.1, 5.5])

print("Titik data asli:")
for i, (point, value) in enumerate(zip(points, values)):
    print(f"  Titik {i+1}: ({point[0]}, {point[1]}) -> nilai: {value}")

# Grid target yang beraturan
grid_x, grid_y = np.mgrid[0:5:5j, 0:5:5j]

# Interpolasi
grid_z_linear = griddata(points, values, (grid_x, grid_y), method='linear')
grid_z_cubic = griddata(points, values, (grid_x, grid_y), method='cubic')

print("\nHasil interpolasi pada grid 5x5 (dibulatkan):")
print("Metode linear:")
print(np.round(grid_z_linear, 2))
print("\nMetode cubic:")
print(np.round(grid_z_cubic, 2))

# 2. Analisis sinyal
print("\n\n2. ANALISIS SINYAL (FILTERING)")
print("-" * 40)

# Membuat sinyal contoh
fs = 1000  # Frekuensi sampling 1000 Hz
t = np.linspace(0, 1, fs, endpoint=False)

# Sinyal bersih: 10 Hz + 50 Hz
sinyal_bersih = np.sin(2 * np.pi * 10 * t) + 0.5 * np.sin(2 * np.pi * 50 * t)

# Tambahkan noise
noise = 0.8 * np.random.randn(len(t))
sinyal_noisy = sinyal_bersih + noise

print(f"Parameter sinyal:")
print(f"  - Frekuensi sampling: {fs} Hz")
print(f"  - Durasi: 1 detik")
print(f"  - Jumlah sampel: {len(t)}")
print(f"  - Sinyal asli: 10 Hz + 50 Hz")
print(f"  - Noise: Gaussian (amplitude 0.8)")

# Desain filter low-pass (mempertahankan < 30 Hz)
b, a = signal.butter(4, 30, 'low', fs=fs)

# Terapkan filter
sinyal_filtered = signal.filtfilt(b, a, sinyal_noisy)

print(f"\nFilter yang digunakan:")
print(f"  - Jenis: Butterworth low-pass")
print(f"  - Order: 4")
print(f"  - Frekuensi cutoff: 30 Hz")
print(f"  - Metode: filtfilt (zero-phase filtering)")

# 3. Curve fitting (kecocokan kurva)
print("\n\n3. CURVE FITTING")
print("-" * 40)

# Model fungsi: waktu tempuh = jarak / kecepatan
def model_waktu_tempuh(jarak, kecepatan):
    return jarak / kecepatan

# Data observasi (dengan sedikit noise)
jarak_obs = np.array([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000])
waktu_obs = jarak_obs / 2000 + np.random.normal(0, 0.01, len(jarak_obs))

print("Data observasi waktu tempuh gelombang:")
for i, (jarak, waktu) in enumerate(zip(jarak_obs, waktu_obs)):
    print(f"  Jarak {jarak:4d} m -> waktu {waktu:.4f} s")

# Lakukan curve fitting
popt, pcov = curve_fit(model_waktu_tempuh, jarak_obs, waktu_obs, p0=[2500])
kecepatan_estimasi = popt[0]
kecepatan_error = np.sqrt(pcov[0, 0])

print(f"\nHasil curve fitting:")
print(f"  - Estimasi kecepatan medium: {kecepatan_estimasi:.2f} ± {kecepatan_error:.2f} m/s")
print(f"  - Waktu tempuh teoritis untuk 500 m: {model_waktu_tempuh(500, kecepatan_estimasi):.4f} s")
print(f"  - Waktu tempuh observasi untuk 500 m: {waktu_obs[4]:.4f} s")

# 4. Operasi matriks lanjutan
print("\n\n4. OPERASI MATRIKS LANJUTAN")
print("-" * 40)

# Membuat matriks contoh
A = np.array([[3, 1, 2], [1, 5, 3], [2, 3, 8]])
B = np.array([[10], [20], [30]])

print(f"Matriks A (3x3):\n{A}")
print(f"\nVektor B (3x1):\n{B}")

# Dekomposisi LU
from scipy.linalg import lu
P, L, U = lu(A)

print(f"\nDekomposisi LU matriks A:")
print(f"Matriks P (permutasi):\n{P}")
print(f"Matriks L (lower triangular):\n{L}")
print(f"Matriks U (upper triangular):\n{U}")

# Verifikasi: PA = LU
print(f"\nVerifikasi PA = LU:")
print(f"PA:\n{P @ A}")
print(f"LU:\n{L @ U}")

# Nilai eigen dan vektor eigen
from scipy.linalg import eig
eigenvalues, eigenvectors = eig(A)

print(f"\nNilai eigen matriks A:")
for i, val in enumerate(eigenvalues):
    print(f"  λ{i+1} = {val:.4f}")

print("\n" + "=" * 60)
print("CONTOH SCIPY SELESAI")
print("=" * 60)

# Catatan: Plotting dinonaktifkan untuk menjaga konsistensi output
print("\nCatatan: Plotting visualisasi dinonaktifkan untuk fokus pada output teks.")
print("Untuk melihat plot, aktifkan kode plotting di komentar.")