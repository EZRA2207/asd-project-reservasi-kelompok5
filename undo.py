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