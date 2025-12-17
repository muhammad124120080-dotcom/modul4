"""
buat_data_mikroseismik.py
Membuat data mikroseismik contoh untuk tugas praktikum
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def main():
    print("=" * 60)
    print("MEMBUAT DATA MIKROSEISMIK CONTOH")
    print("=" * 60)
    
    # Set seed untuk hasil yang konsisten
    np.random.seed(42)
    
    # Jumlah data
    n_data = 150
    
    # Waktu mulai
    start_time = datetime(2024, 3, 1, 0, 0, 0)
    
    print(f"\nMembuat {n_data} data mikroseismik...")
    
    # Generate data acak yang realistis
    data = {
        'Waktu_UTC': [],
        'X_m': [],
        'Y_m': [],
        'Z_m': [],
        'Magnitudo': []
    }
    
    for i in range(n_data):
        # Waktu: setiap 2-8 jam sekali
        waktu = start_time + timedelta(hours=i*4 + np.random.uniform(-2, 2))
        data['Waktu_UTC'].append(waktu.strftime('%Y-%m-%d %H:%M:%S'))
        
        # Koordinat X: -1000 hingga 1000 meter
        data['X_m'].append(np.random.uniform(-1000, 1000))
        
        # Koordinat Y: -800 hingga 1200 meter
        data['Y_m'].append(np.random.uniform(-800, 1200))
        
        # Kedalaman Z: -2000 hingga -500 meter (negatif karena di bawah permukaan)
        # Distribusi: sebagian besar di kedalaman menengah
        if i < 0.6 * n_data:  # 60% data di kedalaman menengah
            data['Z_m'].append(np.random.uniform(-1200, -800))
        elif i < 0.9 * n_data:  # 30% data di kedalaman dangkal
            data['Z_m'].append(np.random.uniform(-800, -500))
        else:  # 10% data di kedalaman dalam
            data['Z_m'].append(np.random.uniform(-2000, -1200))
        
        # Magnitudo: 0.8 hingga 3.5
        # Distribusi: sebagian besar magnitudo kecil
        base_mag = np.random.exponential(0.5) + 0.8
        if base_mag > 3.5:
            base_mag = 3.5
        data['Magnitudo'].append(round(base_mag, 2))
    
    # Buat DataFrame
    df = pd.DataFrame(data)
    
    # Tambahkan beberapa data "tidak valid" untuk testing
    print("\nMenambahkan data tidak valid untuk testing...")
    
    # 1. Data dengan magnitudo <= 0 (5 data)
    invalid_indices = np.random.choice(range(20, 40), 5, replace=False)
    for idx in invalid_indices:
        df.loc[idx, 'Magnitudo'] = np.random.uniform(-1, 0)
        print(f"  - Data {idx}: Magnitudo = {df.loc[idx, 'Magnitudo']:.2f} (<= 0)")
    
    # 2. Data dengan magnitudo NaN (3 data)
    nan_indices = np.random.choice(range(60, 80), 3, replace=False)
    for idx in nan_indices:
        df.loc[idx, 'Magnitudo'] = np.nan
        print(f"  - Data {idx}: Magnitudo = NaN")
    
    # 3. Data dengan koordinat NaN (2 data)
    coord_nan_idx = np.random.choice(range(100, 120), 2, replace=False)
    for idx in coord_nan_idx:
        col = np.random.choice(['X_m', 'Y_m'], 1)[0]
        df.loc[idx, col] = np.nan
        print(f"  - Data {idx}: {col} = NaN")
    
    # Simpan ke CSV
    output_file = 'data_mikroseismik.csv'
    df.to_csv(output_file, index=False)
    
    print(f"\n✓ Data berhasil disimpan sebagai '{output_file}'")
    
    # Tampilkan statistik
    print("\n" + "=" * 60)
    print("STATISTIK DATA YANG DIBUAT")
    print("=" * 60)
    
    print(f"\nJumlah total data: {len(df)}")
    print(f"Periode waktu: {df['Waktu_UTC'].min()} hingga {df['Waktu_UTC'].max()}")
    
    # Statistik numerik
    print("\nStatistik numerik:")
    print(f"  X_m:    {df['X_m'].min():.1f} hingga {df['X_m'].max():.1f} m")
    print(f"  Y_m:    {df['Y_m'].min():.1f} hingga {df['Y_m'].max():.1f} m")
    print(f"  Z_m:    {df['Z_m'].min():.1f} hingga {df['Z_m'].max():.1f} m")
    print(f"  Magnitudo: {df['Magnitudo'].min():.2f} hingga {df['Magnitudo'].max():.2f}")
    
    # Data tidak valid
    print(f"\nData dengan masalah:")
    magnitudo_invalid = df[(df['Magnitudo'] <= 0) | df['Magnitudo'].isna()]
    print(f"  - Magnitudo tidak valid: {len(magnitudo_invalid)} data")
    
    koordinat_nan = df[df[['X_m', 'Y_m', 'Z_m']].isna().any(axis=1)]
    print(f"  - Koordinat NaN: {len(koordinat_nan)} data")
    
    # Contoh 5 baris pertama
    print("\n5 baris pertama data:")
    print(df.head())
    
    print("\n" + "=" * 60)
    print("DATA SIAP DIGUNAKAN UNTUK TUGAS PRAKTIKUM")
    print("=" * 60)
    
    print("\nPetunjuk penggunaan:")
    print("1. File 'data_mikroseismik.csv' sudah tersedia")
    print("2. Jalankan skrip 'analisis_seismik.py' untuk tugas praktikum")
    print("3. Data mengandung 10 data 'tidak valid' untuk testing data cleaning")

if __name__ == "__main__":
    main()