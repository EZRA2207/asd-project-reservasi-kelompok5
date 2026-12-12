"""
Sistem Reservasi - Tahap 2 & Tahap 3
Modul Riwayat Booking menggunakan Doubly Linked List (R1 - R4 + U4)
"""

from datetime import datetime


class Node:
    """Node untuk Doubly Linked List yang menyimpan satu catatan riwayat."""

    def __init__(self, data: dict):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedListRiwayat:
    """Struktur data Doubly Linked List dengan pointer head dan tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0

    def is_empty(self) -> bool:
        return self.head is None

    def insert_akhir(self, data: dict) -> None:
        node_baru = Node(data)
        if self.is_empty():
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self.jumlah += 1


daftar_riwayat = DoublyLinkedListRiwayat()
_counter_no_urut = 0


def _cetak_header_tabel() -> None:
    garis = "-" * 115
    print(garis)
    print(
        f"{'No':<4} {'Waktu':<21} {'Aksi':<20} {'Kode':<8} "
        f"{'Nama Pemesan':<18} {'Nilai Lama':<20} {'Nilai Baru':<20}"
    )
    print(garis)


def _cetak_baris_riwayat(data: dict) -> None:
    label_aksi = data["aksi"]
    if data["aksi"] == "UNDO" and data.get("aksi_dibatalkan", "-") != "-":
        label_aksi = f"UNDO ({data['aksi_dibatalkan']})"

    print(
        f"{data['no_urut']:<4} {data['waktu']:<21} {label_aksi:<20} "
        f"{data['kode_reservasi']:<8} {data['nama_pemesan']:<18} "
        f"{data['nilai_lama']:<20} {data['nilai_baru']:<20}"
    )


# --- R1 & U4: CATAT RIWAYAT OTOMATIS ---
def catat_riwayat(
    aksi: str,
    kode_reservasi: str,
    nama_pemesan: str,
    nilai_lama: str,
    nilai_baru: str,
    aksi_dibatalkan: str = "-",
) -> None:
    global _counter_no_urut
    _counter_no_urut += 1

    riwayat_baru = {
        "no_urut": _counter_no_urut,
        "aksi": aksi,
        "aksi_dibatalkan": aksi_dibatalkan,
        "kode_reservasi": kode_reservasi,
        "nama_pemesan": nama_pemesan,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    daftar_riwayat.insert_akhir(riwayat_baru)
    print("Riwayat tercatat.")


# --- R2: TAMPILKAN SELURUH RIWAYAT ---
def tampilkan_semua_riwayat() -> None:
    print("\n" + "=" * 50)
    print("           SELURUH RIWAYAT RESERVASI")
    print("=" * 50)

    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        print("=" * 50)
        return

    jumlah_tambah = 0
    jumlah_ubah = 0
    jumlah_hapus = 0
    jumlah_undo = 0
    jumlah_waiting_naik = 0

    _cetak_header_tabel()

    current = daftar_riwayat.head
    while current is not None:
        data = current.data
        _cetak_baris_riwayat(data)

        if data["aksi"] == "TAMBAH":
            jumlah_tambah += 1
        elif data["aksi"] == "UBAH_STATUS":
            jumlah_ubah += 1
        elif data["aksi"] == "HAPUS":
            jumlah_hapus += 1
        elif data["aksi"] == "UNDO":
            jumlah_undo += 1
        elif data["aksi"] == "WAITING_NAIK":
            jumlah_waiting_naik += 1

        current = current.next

    print("-" * 115)
    print(
        f"Ringkasan: TAMBAH {jumlah_tambah} | UBAH_STATUS {jumlah_ubah} | "
        f"HAPUS {jumlah_hapus} | UNDO {jumlah_undo}| "
        f"WAITING_NAIK {jumlah_waiting_naik} | Total {daftar_riwayat.jumlah}"
    )
    print("=" * 50)


# --- R3: TAMPILKAN RIWAYAT PER RESERVASI ---
def tampilkan_riwayat_per_reservasi() -> None:
    print("\n" + "=" * 50)
    print("         RIWAYAT PER KODE RESERVASI")
    print("=" * 50)

    kode_cari = input("Masukkan Kode Reservasi yang dicari: ").strip()
    if not kode_cari:
        print("Error: Kode reservasi tidak boleh kosong.")
        print("=" * 50)
        return

    if daftar_riwayat.is_empty():
        print(f"Tidak ada riwayat untuk reservasi dengan kode '{kode_cari}'.")
        print("=" * 50)
        return

    jumlah_cocok = 0
    current = daftar_riwayat.head
    while current is not None:
        if current.data["kode_reservasi"].lower() == kode_cari.lower():
            jumlah_cocok += 1
        current = current.next

    if jumlah_cocok == 0:
        print(f"Tidak ada riwayat untuk reservasi dengan kode '{kode_cari}'.")
        print("=" * 50)
        return

    _cetak_header_tabel()
    current = daftar_riwayat.head
    while current is not None:
        if current.data["kode_reservasi"].lower() == kode_cari.lower():
            _cetak_baris_riwayat(current.data)
        current = current.next

    print("-" * 115)
    print(f"Menampilkan {jumlah_cocok} riwayat untuk reservasi {kode_cari.upper()}.")
    print("=" * 50)


# --- R4: RIWAYAT TERBARU LEBIH DULU ---
def tampilkan_riwayat_terbaru() -> None:
    print("\n" + "=" * 50)
    print("            RIWAYAT TERBARU (N DATA)")
    print("=" * 50)

    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        print("=" * 50)
        return

    n_input = input("Masukkan jumlah riwayat terbaru yang ingin ditampilkan (N): ").strip()
    if not n_input.isdigit() or int(n_input) <= 0:
        print("Error: N harus berupa angka bulat lebih dari 0.")
        print("=" * 50)
        return

    n = int(n_input)

    _cetak_header_tabel()

    current = daftar_riwayat.tail
    ditampilkan = 0
    while current is not None and ditampilkan < n:
        _cetak_baris_riwayat(current.data)
        ditampilkan += 1
        current = current.prev

    print("-" * 115)
    print(f"Menampilkan {ditampilkan} riwayat terbaru.")
    print("=" * 50)