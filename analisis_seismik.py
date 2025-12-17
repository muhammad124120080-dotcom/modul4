"""
analisis_seismik.py
Skrip untuk analisis data mikroseismik - Tugas Praktikum Modul 4
"""

import pandas as pd
import numpy as np
import os

def main():
    print("=" * 60)
    print("ANALISIS DATA MIKROSEISMIK")
    print("=" * 60)
    
    # 1. Membaca & Inspeksi Data
    print("\n1. MEMBACA & INSPEKSI DATA")
    print("-" * 40)
    
    try:
        # Membaca file CSV
        df = pd.read_csv('data_mikroseismik.csv')
        print(f"✓ Data berhasil dimuat. Dimensi data: {df.shape[0]} baris x {df.shape[1]} kolom")
        
        # Menampilkan 5 baris pertama
        print("\n5 Baris pertama data:")
        print(df.head())
        
        # Inspeksi awal
        print("\nInfo struktur data:")
        df.info()
        
        print("\nStatistik deskriptif data numerik:")
        print(df.describe())
        
    except FileNotFoundError:
        print("✗ ERROR: File 'data_mikroseismik.csv' tidak ditemukan!")
        print("Pastikan file berada di direktori yang sama dengan skrip ini.")
        return
    
    # 2. Pembersihan Data (Data Cleaning)
    print("\n\n2. PEMBERSIHAN DATA (DATA CLEANING)")
    print("-" * 40)
    
    # Menyimpan jumlah data awal
    jumlah_awal = len(df)
    print(f"Jumlah data awal: {jumlah_awal} kejadian")
    
    # Filter: hapus baris dengan Magnitudo <= 0 atau NaN
    kondisi_tidak_valid = (df['Magnitudo'] <= 0) | (df['Magnitudo'].isna())
    jumlah_tidak_valid = kondisi_tidak_valid.sum()
    
    if jumlah_tidak_valid > 0:
        print(f"Ditemukan {jumlah_tidak_valid} data dengan magnitudo tidak valid (<= 0 atau NaN)")
        df = df[~kondisi_tidak_valid].copy()
    
    # Cek nilai NaN di kolom lain
    print("\nPengecekan nilai NaN/hilang:")
    nilai_nan = df.isna().sum()
    for kolom, jumlah in nilai_nan.items():
        if jumlah > 0:
            print(f"  - Kolom '{kolom}': {jumlah} nilai NaN")
    
    # Tangani nilai NaN jika ada
    for kolom in df.columns:
        if df[kolom].dtype in ['float64', 'int64'] and df[kolom].isna().sum() > 0:
            df[kolom].fillna(df[kolom].median(), inplace=True)
            print(f"  - Nilai NaN di kolom '{kolom}' telah diisi dengan median")
    
    print(f"\n✓ Data setelah cleaning: {len(df)} kejadian (tersaring {jumlah_awal - len(df)} data)")
    
    # 3. Konversi Tipe Data
    print("\n\n3. KONVERSI TIPE DATA")
    print("-" * 40)
    
    # Konversi kolom Waktu_UTC menjadi datetime
    try:
        df['Waktu_UTC'] = pd.to_datetime(df['Waktu_UTC'])
        print("✓ Kolom 'Waktu_UTC' berhasil dikonversi ke tipe datetime")
        
        # Menampilkan contoh hasil konversi
        print(f"  Rentang waktu data: {df['Waktu_UTC'].min()} hingga {df['Waktu_UTC'].max()}")
        
    except Exception as e:
        print(f"✗ ERROR dalam konversi datetime: {e}")
    
    # 4. Analisis Jarak (Feature Engineering)
    print("\n\n4. ANALISIS JARAK (FEATURE ENGINEERING)")
    print("-" * 40)
    
    # Titik pusat monitoring (0, 0)
    pusat_x, pusat_y = 0, 0
    
    # Hitung jarak horizontal dari pusat monitoring
    df['Jarak_Horizontal_m'] = np.sqrt(
        (df['X_m'] - pusat_x) ** 2 + 
        (df['Y_m'] - pusat_y) ** 2
    )
    
    print(f"✓ Kolom 'Jarak_Horizontal_m' berhasil ditambahkan")
    print(f"  Jarak minimum: {df['Jarak_Horizontal_m'].min():.2f} m")
    print(f"  Jarak maksimum: {df['Jarak_Horizontal_m'].max():.2f} m")
    print(f"  Jarak rata-rata: {df['Jarak_Horizontal_m'].mean():.2f} m")
    
    # 5. Analisis Statistik & Kriteria
    print("\n\n5. ANALISIS STATISTIK & KRITERIA")
    print("-" * 40)
    
    # a. Identifikasi kejadian dengan magnitudo terbesar dan terkecil
    idx_max = df['Magnitudo'].idxmax()
    idx_min = df['Magnitudo'].idxmin()
    
    gempa_terbesar = df.loc[idx_max]
    gempa_terkecil = df.loc[idx_min]
    
    print("a. Gempa dengan magnitudo terbesar:")
    print(f"   - Waktu: {gempa_terbesar['Waktu_UTC']}")
    print(f"   - Koordinat: (X={gempa_terbesar['X_m']:.1f}, Y={gempa_terbesar['Y_m']:.1f}, Z={gempa_terbesar['Z_m']:.1f})")
    print(f"   - Magnitudo: {gempa_terbesar['Magnitudo']:.2f}")
    print(f"   - Jarak dari pusat: {gempa_terbesar['Jarak_Horizontal_m']:.1f} m")
    
    print("\nb. Gempa dengan magnitudo terkecil:")
    print(f"   - Waktu: {gempa_terkecil['Waktu_UTC']}")
    print(f"   - Koordinat: (X={gempa_terkecil['X_m']:.1f}, Y={gempa_terkecil['Y_m']:.1f}, Z={gempa_terkecil['Z_m']:.1f})")
    print(f"   - Magnitudo: {gempa_terkecil['Magnitudo']:.2f}")
    print(f"   - Jarak dari pusat: {gempa_terkecil['Jarak_Horizontal_m']:.1f} m")
    
    # b. Hitung kedalaman rata-rata
    kedalaman_rata_rata = df['Z_m'].mean()
    print(f"\nc. Kedalaman rata-rata: {kedalaman_rata_rata:.2f} m")
    
    # c. Analisis distribusi kedalaman
    batas_kedalaman = -1600  # dalam meter
    gempa_dangkal = df[df['Z_m'] > batas_kedalaman]
    gempa_dalam = df[df['Z_m'] <= batas_kedalaman]
    
    print(f"d. Distribusi kedalaman:")
    print(f"   - Gempa dangkal (Z > {batas_kedalaman} m): {len(gempa_dangkal)} kejadian")
    print(f"   - Gempa dalam (Z <= {batas_kedalaman} m): {len(gempa_dalam)} kejadian")
    
    # d. Kejadian dalam radius 500 meter
    radius_500m = df[df['Jarak_Horizontal_m'] < 500]
    print(f"\ne. Kejadian dalam radius 500 m dari pusat monitoring:")
    print(f"   - Jumlah: {len(radius_500m)} kejadian")
    if len(radius_500m) > 0:
        print(f"   - Magnitudo rata-rata: {radius_500m['Magnitudo'].mean():.2f}")
        print(f"   - Kedalaman rata-rata: {radius_500m['Z_m'].mean():.2f} m")
    
    # 6. Menulis Laporan
    print("\n\n6. MENULIS LAPORAN")
    print("-" * 40)
    
    try:
        with open('laporan_analisis.txt', 'w', encoding='utf-8') as file:
            file.write("=" * 60 + "\n")
            file.write("LAPORAN ANALISIS DATA MIKROSEISMIK\n")
            file.write("=" * 60 + "\n\n")
            
            file.write("1. INFORMASI UMUM\n")
            file.write("-" * 40 + "\n")
            file.write(f"Jumlah total kejadian valid: {len(df)}\n")
            file.write(f"Periode pengamatan: {df['Waktu_UTC'].min()} hingga {df['Waktu_UTC'].max()}\n")
            file.write(f"Koordinat pusat monitoring: X=0, Y=0\n\n")
            
            file.write("2. GEMPA DENGAN MAGNITUDO TERBESAR\n")
            file.write("-" * 40 + "\n")
            file.write(f"Waktu           : {gempa_terbesar['Waktu_UTC']}\n")
            file.write(f"Koordinat (X,Y,Z): ({gempa_terbesar['X_m']:.1f}, {gempa_terbesar['Y_m']:.1f}, {gempa_terbesar['Z_m']:.1f}) m\n")
            file.write(f"Magnitudo       : {gempa_terbesar['Magnitudo']:.2f}\n")
            file.write(f"Jarak dari pusat: {gempa_terbesar['Jarak_Horizontal_m']:.1f} m\n\n")
            
            file.write("3. GEMPA DENGAN MAGNITUDO TERKECIL\n")
            file.write("-" * 40 + "\n")
            file.write(f"Waktu           : {gempa_terkecil['Waktu_UTC']}\n")
            file.write(f"Koordinat (X,Y,Z): ({gempa_terkecil['X_m']:.1f}, {gempa_terkecil['Y_m']:.1f}, {gempa_terkecil['Z_m']:.1f}) m\n")
            file.write(f"Magnitudo       : {gempa_terkecil['Magnitudo']:.2f}\n")
            file.write(f"Jarak dari pusat: {gempa_terkecil['Jarak_Horizontal_m']:.1f} m\n\n")
            
            file.write("4. ANALISIS KEDALAMAN\n")
            file.write("-" * 40 + "\n")
            file.write(f"Kedalaman rata-rata         : {kedalaman_rata_rata:.2f} m\n")
            file.write(f"Jumlah gempa dangkal (Z > {batas_kedalaman} m): {len(gempa_dangkal)}\n")
            file.write(f"Jumlah gempa dalam (Z <= {batas_kedalaman} m) : {len(gempa_dalam)}\n\n")
            
            file.write("5. ANALISIS JARAK\n")
            file.write("-" * 40 + "\n")
            file.write(f"Jarak rata-rata dari pusat : {df['Jarak_Horizontal_m'].mean():.2f} m\n")
            file.write(f"Jarak minimum              : {df['Jarak_Horizontal_m'].min():.2f} m\n")
            file.write(f"Jarak maksimum             : {df['Jarak_Horizontal_m'].max():.2f} m\n")
            file.write(f"Jumlah kejadian dalam radius 500 m: {len(radius_500m)}\n\n")
            
            file.write("6. STATISTIK LANJUTAN\n")
            file.write("-" * 40 + "\n")
            file.write(f"Magnitudo rata-rata        : {df['Magnitudo'].mean():.2f} ± {df['Magnitudo'].std():.2f}\n")
            file.write(f"Magnitudo minimum          : {df['Magnitudo'].min():.2f}\n")
            file.write(f"Magnitudo maksimum         : {df['Magnitudo'].max():.2f}\n")
            file.write(f"Kedalaman minimum         : {df['Z_m'].min():.2f} m\n")
            file.write(f"Kedalaman maksimum        : {df['Z_m'].max():.2f} m\n\n")
            
            file.write("=" * 60 + "\n")
            file.write("Laporan selesai. Data dianalisis menggunakan Python\n")
            file.write(f"Tanggal pembuatan: {pd.Timestamp.now()}\n")
            file.write("=" * 60 + "\n")
        
        print(f"✓ Laporan berhasil disimpan sebagai 'laporan_analisis.txt'")
        
    except Exception as e:
        print(f"✗ ERROR dalam menyimpan laporan: {e}")
    
    print("\n" + "=" * 60)
    print("ANALISIS SELESAI")
    print("=" * 60)

if __name__ == "__main__":
    main()