"""
Uji wajib Tahap 4 (a sampai f) + Contoh Alur Lengkap Addendum 4.
Memakai KUOTA_SLOT = 1. Jalankan dari folder utama proyek:

    python uji_tahap4.py

Catatan: F4 (update status) milik kelompok bersifat interaktif, jadi di sini
perilakunya ditiru lewat fungsi batalkan() / selesaikan() yang memanggil
rekam_undo dan catat_riwayat dengan format yang sama seperti F4.
"""

import io
from contextlib import redirect_stdout
from unittest.mock import patch

import antrean
import riwayat
import undo
from fitur.tambah_reservasi_baru import tambah_reservasi
from fitur.daftar_waiting_list import daftar_waiting_list, proses_daftar_waiting
from fitur.naikkan_waiting_list import proses_naik
from fitur.lihat_waiting_list import lihat_waiting_list
from undo import undo_terakhir

assert antrean.KUOTA_SLOT == 1, "Pengujian ini memakai KUOTA_SLOT = 1"

X = ("Reg-01", "2026-11-20")
Y = ("Reg-02", "2026-11-21")
hasil = []


# ---------------- alat bantu ----------------
def segar():
    """Kosongkan semua keadaan sebelum tiap uji."""
    antrean.reset_waiting_list()
    undo.undo_stack.clear()
    riwayat.daftar_riwayat.head = None
    riwayat.daftar_riwayat.tail = None
    riwayat.daftar_riwayat.jumlah = 0
    riwayat._counter_no_urut = 0
    return []


def tangkap(fungsi, *args, masukan=None):
    """Jalankan fungsi dengan input() palsu, kembalikan (hasil, teks yang dicetak)."""
    buf = io.StringIO()
    if masukan is None:
        masukan = []
    with patch("builtins.input", side_effect=list(masukan)), redirect_stdout(buf):
        hasil_fungsi = fungsi(*args)
    return hasil_fungsi, buf.getvalue()


def f1(daftar, nama, slot, jenis="Reguler"):
    """Jalankan F1 asli kelompok dengan input otomatis. True jika reservasi bertambah."""
    sebelum = len(daftar)
    _, teks = tangkap(tambah_reservasi, daftar, masukan=[nama, jenis, slot[0], slot[1]])
    return len(daftar) > sebelum, teks


def ubah_status(daftar, kode, status_baru):
    """Meniru F4: ubah status, rekam undo, catat riwayat UBAH_STATUS."""
    for r in daftar:
        if r["kode_reservasi"] == kode:
            lama = r["status"]
            r["status"] = status_baru
            undo.rekam_undo(aksi="UBAH_STATUS", kode_reservasi=kode, data_pulih=lama)
            with redirect_stdout(io.StringIO()):
                riwayat.catat_riwayat("UBAH_STATUS", kode, r["nama_pemesan"], lama, status_baru)
            return


def wl(daftar, nama, slot, jenis="Reguler"):
    return proses_daftar_waiting(daftar, nama, jenis, slot[0], slot[1])


def naik(daftar, slot, pilihan, kode="RSV999"):
    (status, pesan), _ = tangkap(
        proses_naik, daftar, slot[0], slot[1], lambda: pilihan, lambda: kode
    )
    return status, pesan


def nama_antrean(slot):
    q = antrean.waiting_list.get(antrean.kunci_slot(*slot))
    return [p["nama_pemesan"] for p in q.to_list()] if q else []


def aksi_riwayat():
    hasil_aksi, node = [], riwayat.daftar_riwayat.head
    while node is not None:
        hasil_aksi.append(node.data["aksi"])
        node = node.next
    return hasil_aksi


def cek(nama, kondisi):
    hasil.append(bool(kondisi))
    print(("  [LULUS] " if kondisi else "  [GAGAL] ") + nama)


def kode_dari(daftar, nama):
    for r in daftar:
        if r["nama_pemesan"] == nama:
            return r["kode_reservasi"]
    return None


# ---------------- uji wajib ----------------
def uji_a():
    print("Uji (a): FIFO dan kuota")
    d = segar()
    f1(d, "A", X)                                  # RSV001 Aktif
    wl(d, "B", X); wl(d, "C", X); wl(d, "D", X)
    ubah_status(d, "RSV001", "Dibatalkan")
    st, _ = naik(d, X, "y", "RSV002")
    cek("B naik lebih dulu", st == "naik" and kode_dari(d, "B") == "RSV002")
    st, pesan = naik(d, X, "y", "RSV003")
    cek("naik lagi ditolak karena slot penuh", st == "gagal" and "masih penuh" in pesan)
    ubah_status(d, "RSV002", "Dibatalkan")
    st, _ = naik(d, X, "y", "RSV003")
    cek("setelah B dibatalkan, C naik berikutnya", st == "naik" and kode_dari(d, "C") == "RSV003")
    cek("D masih menunggu", nama_antrean(X) == ["D"])


def uji_b():
    print("Uji (b): F1 dan makna 'menempati'")
    d = segar()
    f1(d, "A", X)
    ok1, teks1 = f1(d, "B", X)
    ubah_status(d, "RSV001", "Selesai")
    ok2, _ = f1(d, "B", X)
    ok3, _ = f1(d, "B", Y)
    cek("percobaan 1 ditolak (Aktif menempati)", not ok1 and "terisi 1 dari 1" in teks1)
    cek("percobaan 2 ditolak (Selesai tetap menempati)", not ok2)
    cek("percobaan di slot kosong berhasil", ok3)


def uji_c():
    print("Uji (c): antrean per slot")
    d = segar()
    f1(d, "A", X); f1(d, "B", Y)                   # RSV001 di X, RSV002 di Y
    wl(d, "P", X); wl(d, "Q", Y)
    ubah_status(d, "RSV002", "Dibatalkan")         # kosongkan slot Y saja
    st_y, _ = naik(d, Y, "y", "RSV010")
    st_x, pesan = naik(d, X, "y", "RSV011")
    cek("slot Y naik tanpa terhalang slot X", st_y == "naik")
    cek("slot X ditolak karena masih penuh", st_x == "gagal" and "masih penuh" in pesan)


def uji_d():
    print("Uji (d): titik final dan kuota")
    d = segar()
    f1(d, "A", X)
    wl(d, "B", X)
    ubah_status(d, "RSV001", "Dibatalkan")
    cek("ada entri undo sebelum naik", undo.undo_stack.size() == 2)
    naik(d, X, "y", "RSV002")
    hasil_undo, teks = tangkap(undo_terakhir, d)
    cek("Undo: 'Tidak ada aksi yang bisa dibatalkan.'",
        hasil_undo is None and "Tidak ada aksi yang bisa dibatalkan." in teks)
    cek("slot X berisi tepat satu reservasi Aktif", antrean.hitung_penghuni(d, *X) == 1)


def uji_e():
    print("Uji (e): front() vs dequeue()")
    d = segar()
    f1(d, "A", X)
    wl(d, "B", X); wl(d, "C", X)
    ubah_status(d, "RSV001", "Dibatalkan")
    riwayat_sebelum, undo_sebelum = len(aksi_riwayat()), undo.undo_stack.size()
    st, _ = naik(d, X, "n")
    cek("n: pemesan tetap terdepan, ukuran tetap", st == "kembali" and nama_antrean(X) == ["B", "C"])
    cek("n: tidak ada riwayat baru", len(aksi_riwayat()) == riwayat_sebelum)
    st, _ = naik(d, X, "t")
    cek("t: B keluar, C jadi terdepan", st == "keluar" and nama_antrean(X) == ["C"])
    cek("t: tidak ada reservasi baru", len(d) == 1)
    cek("t: tidak ada riwayat baru dan stack undo tidak berubah",
        len(aksi_riwayat()) == riwayat_sebelum and undo.undo_stack.size() == undo_sebelum)


def uji_f():
    print("Uji (f): antrean kosong")
    d = segar()
    st, pesan = naik(d, X, "y")
    cek("naik tanpa waiting list: tidak crash, pesan benar",
        st == "gagal" and pesan.startswith("Tidak ada waiting list"))
    q = antrean.Queue()
    cek("dequeue dan front pada Queue kosong aman", q.dequeue() is None and q.front() is None)
    _, teks = tangkap(lihat_waiting_list, d)
    cek("lihat waiting list kosong: 'Belum ada waiting list.'", "Belum ada waiting list." in teks)
    cek("tidak ada catatan riwayat baru", aksi_riwayat() == [])


def uji_alur():
    print("Contoh Alur Lengkap (12 langkah)")
    d = segar()
    A = ("Reg-01", "2026-11-20")
    ok, _ = f1(d, "Budi Santoso", A)
    cek("1. RSV001 Aktif, stack undo = 1", ok and undo.undo_stack.size() == 1)
    ok, teks = f1(d, "Sari", A)
    cek("2. F1 ditolak (terisi 1 dari 1)", not ok and "terisi 1 dari 1" in teks)
    ok, pesan = wl(d, "Sari", A)
    cek("3. Sari: no. waiting 1, posisi 1", ok and "no. waiting 1, posisi 1" in pesan)
    ok, pesan = proses_daftar_waiting(d, "Tono", "Reguler", "REG-01", "2026-11-20")
    cek("4. Tono: no. waiting 2, posisi 2 (huruf besar dianggap sama)",
        ok and "no. waiting 2, posisi 2" in pesan)
    ok, pesan = wl(d, "Uci", ("Reg-02", "2026-11-20"))
    cek("5. Uci ditolak, slot lain masih tersedia", not ok and "masih tersedia" in pesan)
    st, pesan = naik(d, A, "y", "RSV002")
    cek("6. naik ditolak (masih penuh)", st == "gagal" and "terisi 1 dari 1" in pesan)
    ubah_status(d, "RSV001", "Dibatalkan")
    cek("7. RSV001 Dibatalkan, stack undo = 2", undo.undo_stack.size() == 2)
    ok, teks = f1(d, "Dewi", A)
    cek("8. F1 Dewi ditolak (2 pemesan di waiting list)",
        not ok and "ada 2 pemesan di waiting list" in teks)
    st, _ = naik(d, A, "y", "RSV002")
    cek("9. Sari naik jadi RSV002, stack undo dikosongkan",
        st == "naik" and undo.undo_stack.size() == 0 and nama_antrean(A) == ["Tono"])
    hasil_undo, teks = tangkap(undo_terakhir, d)
    status_rsv001 = [r["status"] for r in d if r["kode_reservasi"] == "RSV001"][0]
    cek("10. Undo kosong; RSV001 tetap Dibatalkan",
        hasil_undo is None and status_rsv001 == "Dibatalkan")
    st, pesan = naik(d, A, "y", "RSV004")
    cek("11. naik ditolak, Dibatalkan tidak dihitung", st == "gagal" and "terisi 1 dari 1" in pesan)
    _, teks = tangkap(lihat_waiting_list, d)
    print("--- 12. Lihat waiting list ---" + teks.rstrip())
    cek("12. kuota 1, terisi 1, menunggu 1, berikutnya Tono",
        "Slot: Reg-01 pada 2026-11-20 (kuota 1, terisi 1, menunggu 1)" in teks
        and "Berikutnya: Tono." in teks)
    cek("Riwayat = TAMBAH, UBAH_STATUS, WAITING_NAIK",
        aksi_riwayat() == ["TAMBAH", "UBAH_STATUS", "WAITING_NAIK"])


def uji_tambahan():
    print("Tambahan: kode salah tidak membuat pemesan hilang")
    d = segar()
    f1(d, "A", X); wl(d, "B", X)
    ubah_status(d, "RSV001", "Dibatalkan")
    urutan = iter(["rs", "RSV001", "RSV002"])      # terlalu pendek, duplikat, valid
    (st, _), teks = tangkap(proses_naik, d, X[0], X[1], lambda: "y", lambda: next(urutan))
    cek("kode salah diminta ulang sampai valid, B tetap naik", st == "naik")
    d = segar()
    f1(d, "A", X); wl(d, "B", X)
    ubah_status(d, "RSV001", "Dibatalkan")
    st, _ = naik(d, X, "y", "batal")
    cek("'batal' pada kode: B tetap terdepan", st == "kembali" and nama_antrean(X) == ["B"])
    d = segar()
    f1(d, "A", X)
    _, teks = tangkap(daftar_waiting_list, d,
                           masukan=["", "Sari", "xx", "Reguler", "VIP-01", "Reg-01", "2026-13-40", "2026-11-20"])
    cek("Q3 interaktif: tiap isian yang salah diminta ulang lalu masuk",
        nama_antrean(X) == ["Sari"] and "no. waiting 1, posisi 1" in teks)


if __name__ == "__main__":
    for fungsi in (uji_a, uji_b, uji_c, uji_d, uji_e, uji_f, uji_alur, uji_tambahan):
        fungsi()
        print()
    print(f"Ringkasan: {sum(hasil)} dari {len(hasil)} pengecekan lulus.")
    raise SystemExit(0 if all(hasil) else 1)
