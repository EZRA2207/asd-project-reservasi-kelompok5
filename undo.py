class Stack:
    def __init__(self):
        self.items = []

    # Menambahkan data ke Stack
    def push(self, item):
        self.items.append(item)

    # Mengambil dan menghapus data paling atas
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    # Melihat data paling atas tanpa menghapusnya
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    # Memeriksa apakah Stack kosong
    def is_empty(self):
        return len(self.items) == 0

    # Menghitung jumlah data dalam Stack
    def size(self):
        return len(self.items)

    
# Stack untuk menyimpan riwayat aksi
undo_stack = Stack()
redo_stack = Stack()


# Fungsi untuk merekam aksi
def record_action(action):
    undo_stack.push(action)

    # Menghapus riwayat redo jika ada aksi baru
    redo_stack.items.clear()

    print("Aksi berhasil direkam:", action)

def undo_terakhir(daftar_reservasi):
    if undo_stack.is_empty():
        print("Tidak ada aksi untuk dibatalkan")
        return None

    aksi = undo_stack.peek()

    if not isinstance(aksi, dict):
        print("Format data aksi tidak valid.")
        return None

    jenis_aksi = aksi.get("aksi")
    reservasi = aksi.get("reservasi")

    if jenis_aksi == "TAMBAH":
        kode = reservasi["kode_reservasi"]

        for data in daftar_reservasi:
            if data["kode_reservasi"] == kode:
                daftar_reservasi.remove(data)
                break

        pesan = "Penambahan reservasi dibatalkan."

    elif jenis_aksi == "UBAH_STATUS":
        kode = reservasi["kode_reservasi"]
        status_lama = aksi["status_lama"]

        for data in daftar_reservasi:
            if data["kode_reservasi"] == kode:
                data["status"] = status_lama
                break

        pesan = "Status reservasi berhasil dikembalikan."

    elif jenis_aksi == "HAPUS":
        posisi = aksi["posisi"]
        daftar_reservasi.insert(posisi, reservasi)

        pesan = "Reservasi yang dihapus berhasil dikembalikan."

    else:
        print("Jenis aksi tidak dikenali.")
        return None

    undo_stack.pop()

    print(pesan)
    return aksi

# Melihat jumlah dan aksi terakhir dalam Stack
def lihat_aksi_terakhir():
    if undo_stack.is_empty():
        print("Belum ada riwayat aksi")
        print("Jumlah Stack:", undo_stack.size())
        return None

    jumlah = undo_stack.size()
    aksi = undo_stack.peek()

    print("Jumlah Stack:", jumlah)
    print("Aksi terakhir:", aksi)

    return aksi

if __name__ == "__main__":
    # =====================================
    # PENGUJIAN U5
    # =====================================

    print("\n=== PENGUJIAN U5 ===")

    record_action("Menambahkan reservasi A")
    record_action("Menambahkan reservasi B")
    record_action("Mengubah reservasi A")

    ukuran_awal = undo_stack.size()

    lihat_aksi_terakhir()

    ukuran_akhir = undo_stack.size()

    print("Ukuran sebelum:", ukuran_awal)
    print("Ukuran sesudah:", ukuran_akhir)

    if ukuran_awal == ukuran_akhir:
        print("Pengujian U5 BERHASIL")
    else:
        print("Pengujian U5 GAGAL")

    print("Isi Stack:", undo_stack.items)



        # =====================================
    # PENGUJIAN U3
    # =====================================

    print("\n=== PENGUJIAN U3 ===")

    daftar_reservasi = [
        {
            "kode_reservasi": "RSV001",
            "nama_pemesan": "Budi",
            "status": "Aktif"
        }
    ]

    # Pengujian Undo UBAH_STATUS
    reservasi = daftar_reservasi[0]

    reservasi["status"] = "Selesai"

    record_action({
        "aksi": "UBAH_STATUS",
        "reservasi": reservasi,
        "status_lama": "Aktif",
        "status_baru": "Selesai"
    })

    undo_terakhir(daftar_reservasi)

    print("Status setelah Undo:", daftar_reservasi[0]["status"])

        # Pengujian Undo TAMBAH
    reservasi_baru = {
        "kode_reservasi": "RSV002",
        "nama_pemesan": "Andi",
        "status": "Aktif"
    }

    daftar_reservasi.append(reservasi_baru)

    record_action({
        "aksi": "TAMBAH",
        "reservasi": reservasi_baru
    })

    undo_terakhir(daftar_reservasi)

    print("Jumlah reservasi setelah Undo:", len(daftar_reservasi))

        # Pengujian Undo HAPUS
    reservasi_dihapus = daftar_reservasi.pop(0)

    record_action({
        "aksi": "HAPUS",
        "reservasi": reservasi_dihapus,
        "posisi": 0
    })

    undo_terakhir(daftar_reservasi)

    print("Data setelah Undo HAPUS:", daftar_reservasi)

        # =====================================
    # PENGUJIAN POSISI DATA U3
    # =====================================

    print("\n=== PENGUJIAN POSISI DATA U3 ===")

    daftar_reservasi = [
        {"kode_reservasi": "RSV001", "nama_pemesan": "Budi", "status": "Aktif"},
        {"kode_reservasi": "RSV002", "nama_pemesan": "Andi", "status": "Aktif"},
        {"kode_reservasi": "RSV003", "nama_pemesan": "Citra", "status": "Aktif"}
    ]

    # Menyimpan posisi awal reservasi kedua
    posisi_awal = 1

    # Menghapus RSV002
    reservasi_dihapus = daftar_reservasi.pop(posisi_awal)

    record_action({
        "aksi": "HAPUS",
        "reservasi": reservasi_dihapus,
        "posisi": posisi_awal
    })

    print("Sebelum Undo:", [r["kode_reservasi"] for r in daftar_reservasi])

    # Mengembalikan reservasi
    undo_terakhir(daftar_reservasi)

    print("Setelah Undo:", [r["kode_reservasi"] for r in daftar_reservasi])

    # Memeriksa apakah posisi kembali seperti semula
    hasil = [r["kode_reservasi"] for r in daftar_reservasi]

    if hasil == ["RSV001", "RSV002", "RSV003"]:
        print("Pengujian posisi data BERHASIL")
    else:
        print("Pengujian posisi data GAGAL")