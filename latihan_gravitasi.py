"""
latihan_gravitasi.py - Versi PowerShell Compatible
Latihan analisis data gravitasi untuk Modul 4
"""

import pandas as pd
import numpy as np
import os
import sys

def main():
    print("=" * 60)
    print("LATIHAN ANALISIS DATA GRAVITASI - MODUL 4")
    print("Direktori saat ini:", os.getcwd())
    print("=" * 60)
    
    # 1. Buat data contoh jika file tidak ada
    data_file = 'data_gravitasi.csv'
    if not os.path.exists(data_file):
        print(f"\n📁 File '{data_file}' tidak ditemukan")
        print("Membuat data contoh...")
        
        # Data contoh sederhana
        data = {
            'Stasiun': ['G01', 'G02', 'G03', 'G04', 'G05', 'G06', 'G07', 'G08'],
            'Ketinggian_m': [100.5, 152.3, 89.7, 210.2, 175.8, 92.1, 148.6, 198.4],
            'Bacaan_mGal': [979.85, 979.62, 980.12, 979.45, 979.78, 980.05, 979.68, 979.52]
        }
        
        df = pd.DataFrame(data)
        df.to_csv(data_file, index=False)
        print(f"✅ Data contoh berhasil dibuat: {data_file}")
        print(f"   {len(df)} baris data")
    
    # 2. Baca data
    print(f"\n📊 MEMBACA DATA dari {data_file}")
    print("-" * 40)
    
    try:
        df = pd.read_csv(data_file)
        print(f"✅ Berhasil membaca {len(df)} baris data")
        print(f"   Kolom: {', '.join(df.columns)}")
    except Exception as e:
        print(f"❌ Gagal membaca file: {e}")
        return
    
    # 3. Tampilkan data
    print("\n🔍 PREVIEW DATA (5 baris pertama):")
    print(df.head())
    
    # 4. Statistik dasar
    print("\n📈 STATISTIK DESKRIPTIF:")
    print(df.describe())
    
    # 5. Analisis: cari nilai tertinggi dan terendah
    print("\n🎯 ANALISIS BACAN GRAVITASI:")
    
    # Stasiun dengan bacaan terendah
    min_idx = df['Bacaan_mGal'].idxmin()
    min_row = df.loc[min_idx]
    print(f"Stasiun dengan BACAN TERENDAH:")
    print(f"  Stasiun: {min_row['Stasiun']}")
    print(f"  Ketinggian: {min_row['Ketinggian_m']} m")
    print(f"  Bacaan: {min_row['Bacaan_mGal']} mGal")
    
    # Stasiun dengan bacaan tertinggi
    max_idx = df['Bacaan_mGal'].idxmax()
    max_row = df.loc[max_idx]
    print(f"\nStasiun dengan BACAN TERTINGGI:")
    print(f"  Stasiun: {max_row['Stasiun']}")
    print(f"  Ketinggian: {max_row['Ketinggian_m']} m")
    print(f"  Bacaan: {max_row['Bacaan_mGal']} mGal")
    
    # 6. Koreksi udara bebas
    print("\n🧮 KOREKSI UDARA BEBAS:")
    print("Rumus: Koreksi = 0.3086 × Ketinggian (m)")
    
    df['Koreksi_Udara_Bebas'] = 0.3086 * df['Ketinggian_m']
    df['Gravitasi_Terkoreksi'] = df['Bacaan_mGal'] + df['Koreksi_Udara_Bebas']
    
    print("\nHasil koreksi:")
    print(df[['Stasiun', 'Ketinggian_m', 'Bacaan_mGal', 
              'Koreksi_Udara_Bebas', 'Gravitasi_Terkoreksi']].head())
    
    # 7. Simpan hasil
    output_file = 'data_gravitasi_terkoreksi.csv'
    print(f"\n💾 MENYIMPAN HASIL ke {output_file}")
    
    try:
        df.to_csv(output_file, index=False)
        print(f"✅ Berhasil menyimpan {len(df)} baris ke {output_file}")
        
        # Tampilkan ukuran file
        if os.path.exists(output_file):
            size_kb = os.path.getsize(output_file) / 1024
            print(f"   Ukuran file: {size_kb:.2f} KB")
            
    except Exception as e:
        print(f"❌ Gagal menyimpan: {e}")
    
    # 8. Ringkasan
    print("\n" + "=" * 60)
    print("🏁 RINGKASAN PRAKTIKUM")
    print("=" * 60)
    print(f"Total stasiun: {len(df)}")
    print(f"Rentang ketinggian: {df['Ketinggian_m'].min():.1f} - {df['Ketinggian_m'].max():.1f} m")
    print(f"Rentang bacaan: {df['Bacaan_mGal'].min():.2f} - {df['Bacaan_mGal'].max():.2f} mGal")
    print(f"Rata-rata bacaan: {df['Bacaan_mGal'].mean():.2f} mGal")
    print(f"Rata-rata setelah koreksi: {df['Gravitasi_Terkoreksi'].mean():.2f} mGal")
    print("\nFile yang dihasilkan:")
    print(f"1. {data_file} (data asli)")
    print(f"2. {output_file} (hasil koreksi)")
    print("=" * 60)

if __name__ == "__main__":
    main()