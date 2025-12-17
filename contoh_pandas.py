"""
contoh_pandas.py
Contoh-contoh analisis data terstruktur dengan Pandas
"""

import pandas as pd
import numpy as np

print("=" * 60)
print("CONTOH ANALISIS DATA DENGAN PANDAS")
print("=" * 60)

# 1. Membuat DataFrame
print("\n1. MEMBUAT DATAFRAME")
print("-" * 40)

# Dari dictionary
data_dict = {
    'Stasiun': ['G01', 'G02', 'G03', 'G04', 'G05'],
    'Ketinggian_m': [100, 150, 120, 200, 180],
    'Bacaan_mGal': [980.1, 979.8, 980.0, 979.5, 979.9],
    'Latitude': [-6.12, -6.15, -6.13, -6.18, -6.11],
    'Longitude': [106.45, 106.47, 106.43, 106.49, 106.42]
}

df = pd.DataFrame(data_dict)
print("DataFrame dari dictionary:")
print(df)

# 2. Inspeksi data
print("\n\n2. INSPEKSI DATA")
print("-" * 40)

print("5 baris pertama:")
print(df.head())

print("\nInformasi struktur data:")
df.info()

print(f"\nDimensi DataFrame: {df.shape[0]} baris x {df.shape[1]} kolom")

print("\nStatistik deskriptif:")
print(df.describe())

print("\nNilai unik di kolom 'Stasiun':")
print(df['Stasiun'].unique())

# 3. Seleksi data
print("\n\n3. SELEKSI DATA")
print("-" * 40)

# Memilih kolom
print("Kolom 'Stasiun' dan 'Bacaan_mGal':")
print(df[['Stasiun', 'Bacaan_mGal']])

# Memilih baris dengan .iloc (indeks integer)
print("\nBaris ke-1 sampai ke-3 (indeks 0-2):")
print(df.iloc[0:3])

# Memilih baris dengan .loc (berdasarkan label)
print("\nData dengan label/index 2:")
print(df.loc[2])

# 4. Filtering data
print("\n\n4. FILTERING DATA")
print("-" * 40)

# Filter sederhana
print("Stasiun dengan ketinggian > 130 m:")
print(df[df['Ketinggian_m'] > 130])

# Filter kompleks
print("\nStasiun dengan ketinggian > 130 m DAN bacaan < 980 mGal:")
kondisi = (df['Ketinggian_m'] > 130) & (df['Bacaan_mGal'] < 980.0)
print(df[kondisi])

# 5. Operasi pada kolom
print("\n\n5. OPERASI PADA KOLOM")
print("-" * 40)

# Menambah kolom baru
df['Koreksi_Udara_Bebas'] = 0.3086 * df['Ketinggian_m']
df['Gravitasi_Terkoreksi'] = df['Bacaan_mGal'] + df['Koreksi_Udara_Bebas']

print("DataFrame dengan kolom baru:")
print(df)

# Operasi statistik per kolom
print(f"\nRata-rata bacaan: {df['Bacaan_mGal'].mean():.2f} mGal")
print(f"Standar deviasi ketinggian: {df['Ketinggian_m'].std():.2f} m")

# 6. Handling missing data
print("\n\n6. HANDLING MISSING DATA")
print("-" * 40)

# Membuat DataFrame dengan missing values
df_missing = df.copy()
df_missing.loc[2, 'Bacaan_mGal'] = np.nan
df_missing.loc[4, 'Ketinggian_m'] = np.nan

print("DataFrame dengan missing values:")
print(df_missing)

print("\nCek missing values:")
print(df_missing.isna().sum())

# Mengisi missing values
df_filled = df_missing.copy()
df_filled['Bacaan_mGal'].fillna(df_filled['Bacaan_mGal'].mean(), inplace=True)
df_filled['Ketinggian_m'].fillna(df_filled['Ketinggian_m'].median(), inplace=True)

print("\nSetelah mengisi missing values:")
print(df_filled)

# 7. Grouping dan agregasi
print("\n\n7. GROUPING DAN AGREGASI")
print("-" * 40)

# Menambahkan kolom kategori
df['Kategori'] = pd.cut(df['Ketinggian_m'], 
                        bins=[0, 120, 180, 250], 
                        labels=['Rendah', 'Sedang', 'Tinggi'])

print("DataFrame dengan kategori ketinggian:")
print(df)

# Grouping berdasarkan kategori
grouped = df.groupby('Kategori')
print("\nStatistik per kategori ketinggian:")
print(grouped.agg({
    'Bacaan_mGal': ['mean', 'std', 'count'],
    'Ketinggian_m': 'mean'
}))

print("\n" + "=" * 60)
print("CONTOH PANDAS SELESAI")
print("=" * 60)