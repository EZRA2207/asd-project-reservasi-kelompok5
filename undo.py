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

    # Membatalkan aksi terakhir
def undo_terakhir():
    if undo_stack.is_empty():
        print("Tidak ada aksi untuk dibatalkan")
        return None

    aksi = undo_stack.pop()
    print("Aksi dibatalkan:", aksi)
    return aksi


record_action("Menambahkan reservasi A")
record_action("Menambahkan reservasi B")

print("Undo Stack:", undo_stack.items)
print("Redo Stack:", redo_stack.items)

# Melihat aksi terakhir tanpa menghapusnya
def lihat_aksi_terakhir():
    if undo_stack.is_empty():
        print("Belum ada riwayat aksi")
        return None

    aksi = undo_stack.peek()
    print("Aksi terakhir:", aksi)
    return aksi
# Pengujian fungsi Undo

print("\n=== PENGUJIAN UNDO ===")

# Merekam beberapa aksi
record_action("Menambahkan reservasi A")
record_action("Menambahkan reservasi B")
record_action("Mengubah reservasi A")

# Melihat aksi terakhir
lihat_aksi_terakhir()

# Membatalkan aksi terakhir
undo_terakhir()

# Melihat aksi setelah Undo
lihat_aksi_terakhir()

# Menampilkan seluruh isi Stack
print("Isi Stack:", undo_stack.items)