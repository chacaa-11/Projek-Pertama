import json
import os
from datetime import datetime

class ManajemenKeuangan:
    def __init__(self, file_data='keuangan.json'):
        self.file_data = file_data
        self.data = self.muat_data()
    
    def muat_data(self):
        """Memuat data dari file JSON"""
        if os.path.exists(self.file_data):
            try:
                with open(self.file_data, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def simpan_data(self):
        """Menyimpan data ke file JSON"""
        with open(self.file_data, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
    
    def tambah_pemasukan(self, bulan, tahun, jumlah, kategori, keterangan):
        """Menambah pemasukan baru"""
        kunci = f"{tahun}-{bulan:02d}"
        
        if kunci not in self.data:
            self.data[kunci] = {"pemasukan": [], "pengeluaran": []}
        
        pemasukan = {
            "tanggal": datetime.now().strftime("%Y-%m-%d"),
            "jumlah": jumlah,
            "kategori": kategori,
            "keterangan": keterangan
        }
        
        self.data[kunci]["pemasukan"].append(pemasukan)
        self.simpan_data()
        print(f"✓ Pemasukan Rp {jumlah:,} berhasil ditambahkan ke {bulan}/{tahun}")
    
    def tambah_pengeluaran(self, bulan, tahun, jumlah, kategori, keterangan):
        """Menambah pengeluaran baru"""
        kunci = f"{tahun}-{bulan:02d}"
        
        if kunci not in self.data:
            self.data[kunci] = {"pemasukan": [], "pengeluaran": []}
        
        pengeluaran = {
            "tanggal": datetime.now().strftime("%Y-%m-%d"),
            "jumlah": jumlah,
            "kategori": kategori,
            "keterangan": keterangan
        }
        
        self.data[kunci]["pengeluaran"].append(pengeluaran)
        self.simpan_data()
        print(f"✓ Pengeluaran Rp {jumlah:,} berhasil ditambahkan ke {bulan}/{tahun}")
    
    def hitung_total_pemasukan(self, bulan, tahun):
        """Menghitung total pemasukan dalam bulan tertentu"""
        kunci = f"{tahun}-{bulan:02d}"
        if kunci in self.data:
            return sum(item["jumlah"] for item in self.data[kunci]["pemasukan"])
        return 0
    
    def hitung_total_pengeluaran(self, bulan, tahun):
        """Menghitung total pengeluaran dalam bulan tertentu"""
        kunci = f"{tahun}-{bulan:02d}"
        if kunci in self.data:
            return sum(item["jumlah"] for item in self.data[kunci]["pengeluaran"])
        return 0
    
    def laporan_bulanan(self, bulan, tahun):
        """Menampilkan laporan keuangan bulanan"""
        kunci = f"{tahun}-{bulan:02d}"
        total_pemasukan = self.hitung_total_pemasukan(bulan, tahun)
        total_pengeluaran = self.hitung_total_pengeluaran(bulan, tahun)
        saldo = total_pemasukan - total_pengeluaran
        
        print("\n" + "="*60)
        print(f"LAPORAN KEUANGAN BULANAN - {bulan}/{tahun}")
        print("="*60)
        
        if kunci in self.data and self.data[kunci]["pemasukan"]:
            print("\n--- PEMASUKAN ---")
            for i, item in enumerate(self.data[kunci]["pemasukan"], 1):
                print(f"{i}. {item['kategori']} ({item['keterangan']})")
                print(f"   Rp {item['jumlah']:,} - {item['tanggal']}")
        
        if kunci in self.data and self.data[kunci]["pengeluaran"]:
            print("\n--- PENGELUARAN ---")
            for i, item in enumerate(self.data[kunci]["pengeluaran"], 1):
                print(f"{i}. {item['kategori']} ({item['keterangan']})")
                print(f"   Rp {item['jumlah']:,} - {item['tanggal']}")
        
        print("\n" + "-"*60)
        print(f"Total Pemasukan:    Rp {total_pemasukan:,}")
        print(f"Total Pengeluaran:  Rp {total_pengeluaran:,}")
        print(f"Saldo:              Rp {saldo:,}")
        print("="*60 + "\n")
        
        return {"pemasukan": total_pemasukan, "pengeluaran": total_pengeluaran, "saldo": saldo}
    
    def ringkasan_tahunan(self, tahun):
        """Menampilkan ringkasan keuangan setahun"""
        print("\n" + "="*60)
        print(f"RINGKASAN KEUANGAN TAHUNAN - {tahun}")
        print("="*60)
        
        total_pemasukan_tahun = 0
        total_pengeluaran_tahun = 0
        
        for bulan in range(1, 13):
            kunci = f"{tahun}-{bulan:02d}"
            if kunci in self.data:
                pemasukan = sum(item["jumlah"] for item in self.data[kunci]["pemasukan"])
                pengeluaran = sum(item["jumlah"] for item in self.data[kunci]["pengeluaran"])
                saldo = pemasukan - pengeluaran
                
                total_pemasukan_tahun += pemasukan
                total_pengeluaran_tahun += pengeluaran
                
                print(f"Bulan {bulan:02d}: Pemasukan: Rp {pemasukan:,} | Pengeluaran: Rp {pengeluaran:,} | Saldo: Rp {saldo:,}")
        
        print("-"*60)
        saldo_tahunan = total_pemasukan_tahun - total_pengeluaran_tahun
        print(f"Total Pemasukan Tahun:    Rp {total_pemasukan_tahun:,}")
        print(f"Total Pengeluaran Tahun:  Rp {total_pengeluaran_tahun:,}")
        print(f"Saldo Akhir Tahun:        Rp {saldo_tahunan:,}")
        print("="*60 + "\n")


def menu_utama():
    """Menampilkan menu utama"""
    keuangan = ManajemenKeuangan()
    
    while True:
        print("\n" + "="*60)
        print("APLIKASI MANAJEMEN KEUANGAN PRIBADI")
        print("="*60)
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Laporan Bulanan")
        print("4. Lihat Ringkasan Tahunan")
        print("5. Cek Saldo (Bulan Ini)")
        print("6. Keluar")
        print("="*60)
        
        pilihan = input("Pilih menu (1-6): ").strip()
        
        if pilihan == "1":
            try:
                bulan = int(input("Bulan (1-12): "))
                tahun = int(input("Tahun: "))
                jumlah = int(input("Jumlah (Rp): "))
                kategori = input("Kategori (Gaji/Bonus/Lain-lain): ")
                keterangan = input("Keterangan: ")
                keuangan.tambah_pemasukan(bulan, tahun, jumlah, kategori, keterangan)
            except ValueError:
                print("❌ Input tidak valid!")
        
        elif pilihan == "2":
            try:
                bulan = int(input("Bulan (1-12): "))
                tahun = int(input("Tahun: "))
                jumlah = int(input("Jumlah (Rp): "))
                kategori = input("Kategori (Makan/Transportasi/Hiburan/Lain-lain): ")
                keterangan = input("Keterangan: ")
                keuangan.tambah_pengeluaran(bulan, tahun, jumlah, kategori, keterangan)
            except ValueError:
                print("❌ Input tidak valid!")
        
        elif pilihan == "3":
            try:
                bulan = int(input("Bulan (1-12): "))
                tahun = int(input("Tahun: "))
                keuangan.laporan_bulanan(bulan, tahun)
            except ValueError:
                print("❌ Input tidak valid!")
        
        elif pilihan == "4":
            try:
                tahun = int(input("Tahun: "))
                keuangan.ringkasan_tahunan(tahun)
            except ValueError:
                print("❌ Input tidak valid!")
        
        elif pilihan == "5":
            sekarang = datetime.now()
            pemasukan = keuangan.hitung_total_pemasukan(sekarang.month, sekarang.year)
            pengeluaran = keuangan.hitung_total_pengeluaran(sekarang.month, sekarang.year)
            saldo = pemasukan - pengeluaran
            print(f"\n--- SALDO BULAN INI ({sekarang.month}/{sekarang.year}) ---")
            print(f"Pemasukan:   Rp {pemasukan:,}")
            print(f"Pengeluaran: Rp {pengeluaran:,}")
            print(f"Saldo:       Rp {saldo:,}\n")
        
        elif pilihan == "6":
            print("\nTerima kasih telah menggunakan Aplikasi Manajemen Keuangan!")
            break
        
        else:
            print("❌ Pilihan tidak valid!")


if __name__ == "__main__":
    menu_utama()
