"""
Sistem Reservasi - Tahap 3
Modul Fitur Undo menggunakan Stack (U1 - U5)
"""

from riwayat import catat_riwayat


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def clear(self):
        """Tambahan Tahap 4: kosongkan stack lewat operasi Stack sendiri."""
        while not self.is_empty():
            self.pop()


# Instance global stack undo
undo_stack = Stack()


# --- TAHAP 4: KOSONGKAN STACK SETELAH NAIK DARI WAITING LIST ---
def kosongkan_undo() -> None:
    """Dipanggil Q4 setelah proses naik berhasil. Naik dari waiting list adalah
    titik final, sehingga aksi sebelumnya tidak boleh dibatalkan lagi."""
    undo_stack.clear()


# --- U2: FUNGSI REKAM AKSI OTOMATIS ---
def rekam_undo(aksi: str, kode_reservasi: str, data_pulih, posisi=None) -> None:
    """Merekam satu entri aksi ke stack undo sesuai format Addendum 3."""
    entri = {
        "aksi": aksi,
        "kode_reservasi": kode_reservasi,
        "data_pulih": data_pulih,
    }
    if posisi is not None:
        entri["posisi"] = posisi

    undo_stack.push(entri)


# --- U3 & U4: UNDO AKSI TERAKHIR + CATAT KE RIWAYAT ---
def undo_terakhir(daftar_reservasi: list):
    if undo_stack.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return None

    entri = undo_stack.pop()
    aksi = entri["aksi"]
    kode = entri["kode_reservasi"]
    data_pulih = entri["data_pulih"]

    if aksi == "TAMBAH":
        target = None
        for r in daftar_reservasi:
            if r["kode_reservasi"] == kode:
                target = r
                break

        if target is not None:
            nama_pemesan = target["nama_pemesan"]
            ringkasan = f"{target['jenis']}; {target['tanggal']}"
            daftar_reservasi.remove(target)

            print(
                f"Undo berhasil: penambahan reservasi {kode} "
                f"atas nama {nama_pemesan} dibatalkan."
            )
            # U4: Catat UNDO ke riwayat
            catat_riwayat(
                aksi="UNDO",
                kode_reservasi=kode,
                nama_pemesan=nama_pemesan,
                nilai_lama=ringkasan,
                nilai_baru="",
                aksi_dibatalkan="TAMBAH",
            )

    elif aksi == "UBAH_STATUS":
        target = None
        for r in daftar_reservasi:
            if r["kode_reservasi"] == kode:
                target = r
                break

        if target is not None:
            nama_pemesan = target["nama_pemesan"]
            status_sekarang = target["status"]
            status_lama = data_pulih  # Selalu "Aktif"
            target["status"] = status_lama

            print(
                f"Undo berhasil: status reservasi {kode} atas nama {nama_pemesan} "
                f"dikembalikan dari {status_sekarang} menjadi {status_lama}."
            )
            # U4: Catat UNDO ke riwayat
            catat_riwayat(
                aksi="UNDO",
                kode_reservasi=kode,
                nama_pemesan=nama_pemesan,
                nilai_lama=status_sekarang,
                nilai_baru=status_lama,
                aksi_dibatalkan="UBAH_STATUS",
            )

    elif aksi == "HAPUS":
        posisi = entri["posisi"]
        reservasi_pulih = data_pulih.copy()
        daftar_reservasi.insert(posisi, reservasi_pulih)

        nama_pemesan = reservasi_pulih["nama_pemesan"]
        ringkasan = f"{reservasi_pulih['jenis']}; {reservasi_pulih['tanggal']}"

        print(
            f"Undo berhasil: reservasi {kode} atas nama {nama_pemesan} "
            "dikembalikan ke daftar."
        )
        # U4: Catat UNDO ke riwayat
        catat_riwayat(
            aksi="UNDO",
            kode_reservasi=kode,
            nama_pemesan=nama_pemesan,
            nilai_lama="",
            nilai_baru=ringkasan,
            aksi_dibatalkan="HAPUS",
        )

    return entri


# --- U5: LIHAT AKSI TERAKHIR ---
def lihat_aksi_terakhir():
    if undo_stack.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return None

    jumlah = undo_stack.size()
    entri = undo_stack.peek()
    aksi = entri["aksi"]
    kode = entri["kode_reservasi"]
    data_pulih = entri["data_pulih"]

    print(f"Aksi yang bisa dibatalkan: {jumlah}")
    if aksi == "UBAH_STATUS":
        print(f"Aksi terakhir: {aksi} reservasi {kode} (status lama: {data_pulih})")
    elif aksi == "HAPUS":
        nama = data_pulih.get("nama_pemesan", "-") if isinstance(data_pulih, dict) else "-"
        print(f"Aksi terakhir: {aksi} reservasi {kode} (atas nama: {nama})")
    else:
        print(f"Aksi terakhir: {aksi} reservasi {kode}")

    return entri