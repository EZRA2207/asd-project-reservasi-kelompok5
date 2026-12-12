"""
Fitur: Q4 Naikkan dari Waiting List + Q5 Catat Riwayat dan Kosongkan Stack Undo
Admin memproses waiting list sebuah slot: pemesan yang paling lama menunggu
dinaikkan menjadi reservasi Aktif jika slot sudah punya tempat kosong.
"""

from antrean import (
    waiting_list,
    kunci_slot,
    slot_penuh,
    hitung_penghuni,
    validasi_kode_baru,
    buang_antrean_kosong,
    KUOTA_SLOT,
)
from fitur.tambah_reservasi_baru import (
    validasi_format_tanggal,
    tambah_reservasi_inti,
    generate_kode_reservasi,
)
from riwayat import catat_riwayat
from undo import kosongkan_undo

PESAN_TANGGAL = "Format tanggal salah. Gunakan format YYYY-MM-DD, contoh: 2026-10-15."


def proses_naik(daftar_reservasi: list, detail: str, tanggal: str,
                minta_pilihan=None, minta_kode=None):
    """Memproses waiting list satu slot.

    minta_pilihan dan minta_kode adalah fungsi tanpa argumen yang mengembalikan teks.
    Bawaannya memakai input() (dibuat begini agar mudah diuji).
    Mengembalikan (status, pesan); status: 'naik', 'keluar', 'kembali', atau 'gagal'.
    """
    detail = detail.strip()
    tanggal = tanggal.strip()

    if minta_pilihan is None:
        minta_pilihan = lambda: input("Pilihan (y = naikkan, t = tidak jadi, n = kembali): ")
    if minta_kode is None:
        saran = generate_kode_reservasi(daftar_reservasi)
        minta_kode = lambda: input(
            f"Kode reservasi baru (saran: {saran}, ketik 'batal' untuk kembali): "
        )

    if not validasi_format_tanggal(tanggal):
        return "gagal", PESAN_TANGGAL

    # Slot harus punya waiting list.
    antrean = waiting_list.get(kunci_slot(detail, tanggal))
    if antrean is None or antrean.is_empty():
        return "gagal", f"Tidak ada waiting list untuk slot {detail} pada {tanggal}."

    # Slot harus belum penuh.
    if slot_penuh(daftar_reservasi, detail, tanggal):
        return "gagal", (
            f"Slot {detail} pada {tanggal} masih penuh "
            f"(terisi {hitung_penghuni(daftar_reservasi, detail, tanggal)} dari {KUOTA_SLOT})."
        )

    # Lihat pemesan terdepan dengan front(). dequeue() BELUM dipanggil.
    depan = antrean.front()
    print(
        f"Pemesan terdepan: no. waiting {depan['no_waiting']}, "
        f"{depan['nama_pemesan']} ({depan['jenis']})"
    )

    while True:
        pilihan = minta_pilihan().strip().lower()
        if pilihan in ("y", "t", "n"):
            break
        print("Pilihan tidak valid. Ketik y, t, atau n.")

    pesan_kembali = (
        f"Proses dibatalkan. Pemesan {depan['nama_pemesan']} tetap berada di urutan terdepan."
    )

    # Pilihan n: kembali, antrean tidak berubah.
    if pilihan == "n":
        return "kembali", pesan_kembali

    # Pilihan t: hanya mengeluarkan pemesan terdepan. Tidak ada reservasi baru,
    # tidak ada riwayat, dan stack undo TIDAK dikosongkan.
    if pilihan == "t":
        antrean.dequeue()
        buang_antrean_kosong(detail, tanggal)
        return "keluar", (
            f"Pemesan {depan['nama_pemesan']} dikeluarkan dari waiting list (tidak jadi)."
        )

    # Pilihan y: validasi kode SEBELUM dequeue(), supaya kode salah tidak
    # membuat pemesan hilang dari antrean.
    while True:
        kode = minta_kode().strip()
        if kode.lower() == "batal":
            return "kembali", pesan_kembali
        pesan_salah = validasi_kode_baru(daftar_reservasi, kode)
        if pesan_salah is None:
            break
        print(pesan_salah)

    pemesan = antrean.dequeue()
    buang_antrean_kosong(detail, tanggal)

    # Buat reservasi Aktif lewat FUNGSI INTI (bukan F1): tidak merekam undo
    # dan tidak mencatat riwayat TAMBAH.
    tambah_reservasi_inti(
        daftar_reservasi,
        kode,
        pemesan["nama_pemesan"],
        pemesan["jenis"],
        pemesan["detail"],
        pemesan["tanggal"],
    )

    # Q5: catat WAITING_NAIK ke riwayat, lalu kosongkan stack undo.
    catat_riwayat(
        aksi="WAITING_NAIK",
        kode_reservasi=kode,
        nama_pemesan=pemesan["nama_pemesan"],
        nilai_lama="-",
        nilai_baru=f"{pemesan['jenis']}; {pemesan['tanggal']}",
    )
    kosongkan_undo()

    return "naik", (
        f"Pemesan {pemesan['nama_pemesan']} dinaikkan dari waiting list: "
        f"reservasi {kode} untuk {pemesan['detail']} pada {pemesan['tanggal']} berstatus Aktif."
    )


def naikkan_waiting_list(daftar_reservasi: list) -> None:
    print("\n=== NAIKKAN DARI WAITING LIST ===")
    detail = input("Detail slot yang diproses (contoh: Reg-01): ").strip()
    tanggal = input("Tanggal slot (YYYY-MM-DD): ").strip()
    _, pesan = proses_naik(daftar_reservasi, detail, tanggal)
    print("\n" + pesan + "\n")
