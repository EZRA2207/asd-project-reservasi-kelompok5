"""
Sistem Reservasi - Tahap 1
Fitur: F6 Hapus Reservasi
"""
from riwayat import catat_riwayat
from undo import rekam_undo


def hapus_reservasi(daftar_reservasi: list) -> None:
    """Menghapus reservasi berdasarkan kode dengan konfirmasi pengguna."""

    print("\n=== HAPUS RESERVASI ===")

    if not daftar_reservasi:
        print("Belum ada data reservasi.")
        return

    kode = input("Masukkan kode reservasi yang ingin dihapus: ").strip()

    if not kode:
        print("Kode reservasi tidak boleh kosong.")
        return

    # Cari reservasi dan simpan indeks posisinya sebelum dihapus
    reservasi_ditemukan = None
    posisi_awal = -1

    for idx, reservasi in enumerate(daftar_reservasi):
        if reservasi["kode_reservasi"].lower() == kode.lower():
            reservasi_ditemukan = reservasi
            posisi_awal = idx
            break

    if reservasi_ditemukan is None:
        print(f"Reservasi dengan kode '{kode}' tidak ditemukan.")
        return

    # Tampilkan detail reservasi sebelum meminta konfirmasi
    print("\nData reservasi yang akan dihapus:")
    print("----------------------------------")
    print(f"Kode reservasi : {reservasi_ditemukan['kode_reservasi']}")
    print(f"Nama pemesan   : {reservasi_ditemukan['nama_pemesan']}")
    print(f"Jenis          : {reservasi_ditemukan['jenis']}")
    print(f"Detail         : {reservasi_ditemukan['detail']}")
    print(f"Tanggal        : {reservasi_ditemukan['tanggal']}")
    print(f"Status         : {reservasi_ditemukan['status']}")
    print("----------------------------------")

    konfirmasi = input("Yakin ingin menghapus reservasi ini? (Y/N): ").strip().upper()

    if konfirmasi == "Y":
        # Buat salinan dictionary sebelum data dihapus dari daftar
        salinan_data = reservasi_ditemukan.copy()
        kode_hapus = salinan_data["kode_reservasi"]
        nama_hapus = salinan_data["nama_pemesan"]
        ringkasan_hapus = f"{salinan_data['jenis']}; {salinan_data['tanggal']}"

        # Hapus berdasarkan indeks agar posisi presisi
        daftar_reservasi.pop(posisi_awal)

        print(
            f"Reservasi {kode_hapus} "
            f"atas nama {nama_hapus} "
            "berhasil dihapus dari sistem."
        )

        # Catat ke riwayat (R1)
        catat_riwayat(
            aksi="HAPUS",
            kode_reservasi=kode_hapus,
            nama_pemesan=nama_hapus,
            nilai_lama=ringkasan_hapus,
            nilai_baru="-",
        )

        # Rekam ke stack undo (U2) hanya setelah konfirmasi Y
        rekam_undo(
            aksi="HAPUS",
            kode_reservasi=kode_hapus,
            data_pulih=salinan_data,
            posisi=posisi_awal,
        )
    else:
        print("Penghapusan dibatalkan.")