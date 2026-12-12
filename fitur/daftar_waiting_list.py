"""
Fitur: Q3 Daftar Waiting List (Tahap 4)
Admin mendaftarkan pemesan ke waiting list untuk slot yang tidak tersedia.
"""

from antrean import slot_tersedia, masukkan_ke_waiting, detail_baku
from fitur.tambah_reservasi_baru import (
    validasi_format_tanggal,
    normalisasi_jenis,
    cek_detail_meja,
)

PESAN_TANGGAL = "Format tanggal salah. Gunakan format YYYY-MM-DD, contoh: 2026-10-15."


def proses_daftar_waiting(daftar_reservasi: list, nama: str, jenis: str,
                          detail: str, tanggal: str):
    """Validasi lalu masukkan pemesan ke waiting list. Mengembalikan (berhasil, pesan)."""
    nama = nama.strip()
    detail = detail.strip()
    tanggal = tanggal.strip()

    if not nama:
        return False, "Nama pemesan tidak boleh kosong."

    jenis_ok = normalisasi_jenis(jenis)
    if not jenis_ok:
        return False, "Jenis hanya boleh diisi Reguler atau VIP."

    if not detail:
        return False, "Detail tidak boleh kosong."

    if not validasi_format_tanggal(tanggal):
        return False, PESAN_TANGGAL

    # Pendaftaran hanya diterima jika slot TIDAK tersedia (penuh atau sudah punya waiting list).
    if slot_tersedia(daftar_reservasi, detail, tanggal):
        return False, (
            f"Slot {detail} pada {tanggal} masih tersedia. "
            f"Gunakan menu Tambah reservasi."
        )

    # Semua validasi lolos: baru no_waiting dinaikkan.
    detail = detail_baku(daftar_reservasi, detail, tanggal)
    item, posisi = masukkan_ke_waiting(nama, jenis_ok, detail, tanggal)
    return True, (
        f"Pemesan {nama} masuk waiting list untuk {detail} pada {tanggal} "
        f"(no. waiting {item['no_waiting']}, posisi {posisi})."
    )


def daftar_waiting_list(daftar_reservasi: list) -> None:
    print("\n=== DAFTAR WAITING LIST ===")
    print("(Kode reservasi tidak ditanyakan, kode ditentukan saat pemesan dinaikkan)\n")

    # Tiap isian diulang sampai valid, sama seperti gaya F1.
    while True:
        nama = input("Atas Nama: ").strip()
        if nama:
            break
        print("Error: Nama pemesan tidak boleh kosong.")

    while True:
        jenis_input = input("Jenis Reservasi (Reguler/VIP): ").strip()
        jenis = normalisasi_jenis(jenis_input)
        if jenis:
            break
        print("Error: Jenis hanya boleh 'Reguler' atau 'VIP'.")

    while True:
        detail = input("Detail Meja (contoh: Reg-01 atau VIP-01): ").strip()
        if not detail:
            print("Error: Detail meja tidak boleh kosong.")
            continue
        if cek_detail_meja(detail, jenis):
            break

    while True:
        tanggal = input("Tanggal Kedatangan (YYYY-MM-DD): ").strip()
        if validasi_format_tanggal(tanggal):
            break
        print(PESAN_TANGGAL)

    _, pesan = proses_daftar_waiting(daftar_reservasi, nama, jenis, detail, tanggal)
    print("\n" + pesan + "\n")
