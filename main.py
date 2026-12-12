"""
Sistem Reservasi Restoran Pawon Dieng
Menu utama untuk menghubungkan fitur F1, F2, F3, F4, F5, dan F6.
"""

import sys
from pathlib import Path
from undo import undo_terakhir, lihat_aksi_terakhir

# Menambahkan folder utama proyek ke jalur pencarian Python
sys.path.insert(0, str(Path(__file__).resolve().parent))

# Import fungsi fitur F1 sampai F6
from fitur.tambah_reservasi_baru import tambah_reservasi
from fitur.tampilkan_semua_reservasi import tampilkan_semua_reservasi
from fitur.cari_reservasi import cari_reservasi
from fitur.update_status_reservasi import update_status_reservasi
from fitur.filter_reservasi_berdasarkan_status import filter_reservasi_berdasarkan_status
from fitur.hapus_reservasi import hapus_reservasi

# Import fungsi fitur Q3, Q4, dan Q6 (Tahap 4: Waiting List)
from fitur.daftar_waiting_list import daftar_waiting_list
from fitur.naikkan_waiting_list import naikkan_waiting_list
from fitur.lihat_waiting_list import lihat_waiting_list

# Import fungsi fitur R2 sampai R4 (Tahap 2)
from riwayat import (
    tampilkan_semua_riwayat,
    tampilkan_riwayat_per_reservasi,
    tampilkan_riwayat_terbaru,
)

def main():
    # Menyimpan data reservasi selama program berjalan
    daftar_reservasi = []

    while True:
        print("\n" + "=" * 40)
        print("    SISTEM RESERVASI RESTORAN PAWON DIENG")
        print("=" * 40)
        print("1. Tambah Reservasi Baru")
        print("2. Tampilkan Semua Reservasi")
        print("3. Cari Reservasi")
        print("4. Update Status Reservasi")
        print("5. Filter Reservasi Berdasarkan Status")
        print("6. Hapus Reservasi")
        print("7. Tampilkan Seluruh Riwayat")
        print("8. Tampilkan Riwayat per Reservasi")
        print("9. Tampilkan Riwayat Terbaru (N Data)")
        print("10. Undo Aksi Terakhir")
        print("11. Lihat Aksi Terakhir")
        print("12. Daftar Waiting List")
        print("13. Naikkan dari Waiting List")
        print("14. Lihat Waiting List")
        print("0. Keluar")
        print("-" * 40)

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_reservasi(daftar_reservasi)

        elif pilihan == "2":
            tampilkan_semua_reservasi(daftar_reservasi)

        elif pilihan == "3":
            cari_reservasi(daftar_reservasi)

        elif pilihan == "4":
            update_status_reservasi(daftar_reservasi)

        elif pilihan == "5":
            filter_reservasi_berdasarkan_status(daftar_reservasi)

        elif pilihan == "6":
            hapus_reservasi(daftar_reservasi)
            
        elif pilihan == "7":
            tampilkan_semua_riwayat()
            
        elif pilihan == "8":
            tampilkan_riwayat_per_reservasi()
            
        elif pilihan == "9":
            tampilkan_riwayat_terbaru()
        
        elif pilihan == "10":
            undo_terakhir(daftar_reservasi)

        elif pilihan == "11":
            lihat_aksi_terakhir()

        elif pilihan == "12":
            daftar_waiting_list(daftar_reservasi)
        
        elif pilihan == "13":
            naikkan_waiting_list(daftar_reservasi)
        
        elif pilihan == "14":
            lihat_waiting_list(daftar_reservasi)
        
        
        elif pilihan == "0":
            print("\nProgram diberhentikan. Terima kasih!\n")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


if __name__ == "__main__":
    main()