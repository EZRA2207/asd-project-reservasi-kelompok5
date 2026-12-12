"""
Sistem Reservasi - Tahap 4
Modul Waiting List menggunakan Queue (Q1)

Isi file ini:
- KUOTA_SLOT           : jumlah reservasi yang boleh menempati satu slot
- class Queue          : Queue buatan sendiri (prinsip FIFO, wadah deque)
- waiting_list         : dictionary {kunci slot: objek Queue}, satu antrean per slot
- fungsi bantu slot    : hitung_penghuni, slot_penuh, jumlah_menunggu, slot_tersedia

Arah import dibuat SATU ARAH supaya tidak terjadi import melingkar:
    fitur/*.py  ->  antrean.py
antrean.py tidak meng-import file fitur apa pun. Daftar reservasi dikirim
sebagai PARAMETER ke fungsi bantu (cara kedua yang disarankan di Addendum 4).
"""

from collections import deque

# Jumlah reservasi yang boleh menempati satu slot (bilangan bulat minimal 1).
# Satu meja satu pemesan per tanggal, jadi nilai bawaan 1.
KUOTA_SLOT = 1

# Status reservasi yang MENEMPATI slot (Dibatalkan tidak menempati slot).
STATUS_MENEMPATI = ("Aktif", "Selesai")


# =============================================================
# Q1: class Queue buatan sendiri
# =============================================================
class Queue:
    """Queue FIFO. Elemen paling kiri deque adalah front."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, item) -> None:
        """Masukkan pemesan dari belakang antrean. O(1)."""
        self._data.append(item)

    def dequeue(self):
        """Keluarkan pemesan terdepan. Antrean kosong mengembalikan None."""
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        """Lihat pemesan terdepan TANPA mengeluarkannya. Kosong -> None."""
        if self.is_empty():
            return None
        return self._data[0]

    peek = front  # nama lain untuk front()

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)

    def to_list(self) -> list:
        """Salinan isi antrean dari depan ke belakang, HANYA untuk tampilan."""
        return list(self._data)


# =============================================================
# Penampung: satu antrean per slot
# =============================================================
# Kunci  : (detail huruf kecil tanpa spasi di tepi, tanggal)
# Nilai  : objek Queue berisi dictionary pemesan menunggu
waiting_list = {}

# Nomor urut pendaftaran waiting list untuk SELURUH sistem, tidak dipakai ulang.
_no_waiting_terakhir = 0


def reset_waiting_list() -> None:
    """Mengosongkan semua waiting list dan nomor urutnya (dipakai saat pengujian)."""
    global _no_waiting_terakhir
    waiting_list.clear()
    _no_waiting_terakhir = 0


# =============================================================
# Q1: fungsi bantu slot (dipakai bersama F1, Q3, Q4, dan Q6)
# =============================================================
def kunci_slot(detail: str, tanggal: str) -> tuple:
    """Kunci slot: detail tidak membedakan huruf besar/kecil dan spasi di tepi."""
    return (detail.strip().lower(), tanggal.strip())


def hitung_penghuni(daftar_reservasi: list, detail: str, tanggal: str) -> int:
    """Jumlah reservasi yang menempati slot (status Aktif atau Selesai)."""
    kunci = kunci_slot(detail, tanggal)
    jumlah = 0
    for r in daftar_reservasi:
        if kunci_slot(r["detail"], r["tanggal"]) == kunci and r["status"] in STATUS_MENEMPATI:
            jumlah += 1
    return jumlah


def slot_penuh(daftar_reservasi: list, detail: str, tanggal: str) -> bool:
    return hitung_penghuni(daftar_reservasi, detail, tanggal) >= KUOTA_SLOT


def jumlah_menunggu(detail: str, tanggal: str) -> int:
    """Jumlah pemesan yang sedang menunggu di slot ini (0 jika belum ada antrean)."""
    antrean = waiting_list.get(kunci_slot(detail, tanggal))
    if antrean is None:
        return 0
    return antrean.size()


def slot_tersedia(daftar_reservasi: list, detail: str, tanggal: str) -> bool:
    """Tersedia = belum penuh DAN tidak punya waiting list."""
    return (
        not slot_penuh(daftar_reservasi, detail, tanggal)
        and jumlah_menunggu(detail, tanggal) == 0
    )


def detail_baku(daftar_reservasi: list, detail: str, tanggal: str) -> str:
    """Penulisan nama slot yang seragam di tampilan: ikuti reservasi yang sudah ada
    di slot itu, atau pemesan pertama di antrean, atau apa adanya."""
    kunci = kunci_slot(detail, tanggal)
    for r in daftar_reservasi:
        if kunci_slot(r["detail"], r["tanggal"]) == kunci:
            return r["detail"]
    antrean = waiting_list.get(kunci)
    if antrean is not None and not antrean.is_empty():
        return antrean.front()["detail"]
    return detail.strip()


def validasi_kode_baru(daftar_reservasi: list, kode: str):
    """Validasi kode seperti F1: tidak kosong, minimal 3 karakter, tidak duplikat.
    Mengembalikan pesan kesalahan, atau None jika kode valid."""
    kode = kode.strip()
    if not kode:
        return "Kode reservasi tidak boleh kosong."
    if len(kode) < 3:
        return "Kode reservasi minimal 3 karakter."
    for r in daftar_reservasi:
        if r["kode_reservasi"].lower() == kode.lower():
            return f"Kode {kode} sudah dipakai reservasi lain."
    return None


# =============================================================
# Operasi di atas penampung (dipakai Q3 dan Q4)
# =============================================================
def masukkan_ke_waiting(nama_pemesan: str, jenis: str, detail: str, tanggal: str):
    """Memasukkan satu pemesan ke antrean slotnya.
    Dipanggil SETELAH semua validasi lolos, supaya no_waiting hanya naik
    jika pemesan benar-benar masuk. Mengembalikan (item, posisi)."""
    global _no_waiting_terakhir
    _no_waiting_terakhir += 1
    item = {
        "no_waiting": _no_waiting_terakhir,
        "nama_pemesan": nama_pemesan,
        "jenis": jenis,
        "detail": detail,
        "tanggal": tanggal,
    }
    kunci = kunci_slot(detail, tanggal)
    if kunci not in waiting_list:
        waiting_list[kunci] = Queue()  # antrean dibuat saat pemesan pertama masuk
    waiting_list[kunci].enqueue(item)
    return item, waiting_list[kunci].size()


def buang_antrean_kosong(detail: str, tanggal: str) -> None:
    """Hapus slot dari penampung jika antreannya sudah kosong."""
    kunci = kunci_slot(detail, tanggal)
    antrean = waiting_list.get(kunci)
    if antrean is not None and antrean.is_empty():
        del waiting_list[kunci]
