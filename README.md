# Sistem Reservasi | Kelompok 5

Project mata kuliah Algoritma dan Struktur Data
Program Studi Sistem Informasi, FTI Universitas Merdeka Malang
Semester 3, Tahun Ajaran 2026/2027

## 1. Deskripsi Sistem

Sistem Reservasi adalah program berbasis Command Line Interface (CLI) yang dibuat menggunakan Python untuk mengelola data reservasi tiket atau ruangan. Sistem ini membantu admin mencatat, menampilkan, mencari, memperbarui status, memfilter, dan menghapus data reservasi.

Data reservasi disimpan menggunakan struktur data list of dictionary (Array of Struct), sesuai materi Algoritma dan Struktur Data Tahap 1.

## 2. Anggota Kelompok

| No. | Nama Anggota          | NIM           | Tanggung Jawab                          |
| :-- | :-------------------- | :------------ | :-------------------------------------- |
| 1   | Gilang Ramadhani      | [2508300027]  | F1: Tambah reservasi baru               |
| 2   | Yosepius Richard Simu | [2508300030]  | F2: Tampilkan semua reservasi           |
| 3   | Fitzartur Ezra Auriel | [2508300044]  | F3: Cari reservasi                      |
| 4   | Stevanus Noel Shanata | [2508300034]  | F4: Update status reservasi             |
| 5   |                       |               | F5: Filter reservasi berdasarkan status |
| 6   | Yohanes Ananto P      | [23083000005] | F6: Hapus reservasi                     |

## 3. Cara Menjalankan Program

Pastikan komputer Anda sudah terinstal Python 3 (versi 3.8 ke atas). Ikuti langkah-langkah berikut untuk menjalankan program:

1. Clone repository ini ke perangkat lokal Anda:

git clone https://github.com/HumanCanAlive/asd-project-reservasi-kelompok2.git

2. Masuk ke direktori repository:

cd asd-project-reservasi-kelompok5

3. Jalankan program utama melalui terminal:

python main.py

## 4. Fitur yang Sudah Ada (Tahap 1: Array & Struct)

Pada Tahap 1 (Checkpoint UTS), sistem telah mengimplementasikan 6 fitur wajib utama:

F1: Tambah Reservasi Baru — Menambahkan data pemesanan lengkap dengan validasi kode unik, non-kosong, pilihan jenis, dan format tanggal YYYY-MM-DD.

F2: Tampilkan Semua Reservasi — Menampilkan seluruh data reservasi dalam bentuk tabel yang rapi beserta indikator status.

F3: Cari Reservasi — Pencarian data berdasarkan Kode Reservasi (exact match) atau Nama Pemesan (partial match).

F4: Update Status Reservasi — Mengubah status pemesanan (menjadi "Selesai" atau "Dibatalkan") dengan aturan status final.

F5: Filter Reservasi Berdasarkan Status — Menyaring dan menampilkan data berdasarkan status tertentu ("Aktif", "Selesai", atau "Dibatalkan").

F6: Hapus Reservasi — Menghapus data reservasi dari sistem yang didahului dengan tampilan detail dan konfirmasi keamanan (y/n).

## 5. Pembagian Tugas

Berikut adalah pembagian tugas pengerjaan modul di dalam kelompok:

Fitzartur Ezra Auriel -- (Ketua) -- Fitur 3 dan 5 Cari Reservasi dan filter reservasi berdasarkan status

- Membuat struktur file github
- Fitur 3 Cari Reservasi
- Fitur 5 filter reservasi berdasarkan status
- Menyusun README.md

Gilang Ramadhani -- Fitur 1 dan 5 tambah reservasi baru dan filter reservasi berdasarkan status

- Fitur 1 tambah reservasi baru
- Fitur 5 filter reservasi berdasarkan status
- Menyusun README.md
- Memperbaiki beberapa isi fitur 4

Yosepius Richard Simu -- Fitur 2 Tampilkan Semua Resevasi

- Fitur 2 Tampilkan Semua Resevasi
- Menyusun Laporan

Stevanus Noel Shanata -- Fitur 4 Update Status Reservasi

- Fitur 4 Update Status Reservasi

Yohanes Ananto P -- Fitur 6 Hapus Reservasi

- Fitur Hapus Reservasi

## Tahap 2: Riwayat Booking dengan Linked List

Tahap 2 menambahkan modul riwayat booking (`riwayat.py`) untuk mencatat setiap perubahan data reservasi (`TAMBAH`, `UBAH_STATUS`, dan `HAPUS`) secara berurutan menggunakan struktur data **Linked List** buatan sendiri (dikembangkan dari *Singly Linked List* menjadi *Doubly Linked List* dengan pointer `head` dan `tail`).

### Fitur Tahap 2

- **R1: Catat Riwayat Otomatis** — Mencatat riwayat secara otomatis melalui `catat_riwayat()` ketika aksi berhasil pada F1 (Tambah), F4 (Update Status setelah valid), atau F6 (Hapus setelah konfirmasi `y`), menggunakan `insert_akhir()` tanpa menyalin kode pencatatan ke tiap fitur.
- **R2: Tampilkan Seluruh Riwayat (Menu 7)** — Menelusuri linked list dari `head` hingga akhir untuk menampilkan tabel riwayat beserta ringkasan jumlah catatan per aksi (`TAMBAH`, `UBAH_STATUS`, `HAPUS`, dan total).
- **R3: Tampilkan Riwayat per Reservasi (Menu 8)** — Mencari dan menampilkan riwayat berdasarkan kecocokan persis (*exact match*) kode reservasi, termasuk reservasi yang sudah dihapus dari daftar utama.
- **R4: Riwayat Terbaru Lebih Dulu (Menu 9)** — Memanfaatkan *Doubly Linked List* dengan pointer `tail` dan `prev` untuk menampilkan `N` catatan terbaru dari yang paling baru ke yang lebih lama, lengkap dengan validasi nilai `N`.

### Pembagian Tugas Tahap 2

- Memperbarui kode yang ada di F4 dan F6 yang ada pada file `riwayat.py` : _(Gilang Ramadhani)_
- Tampilan riwayat/menambahkan (R1, R2, R3, R4), Memperbarui kode di F1, integrasi menu di `main.py`, & update `README.md`: _(Fitzartur Ezra Auriel)_
```[cite: 12, 13]

### Tahap 3: Fitur Undo dengan Stack

- **U1: Modul Stack Undo (`undo.py`)** — Implementasi `class Stack` buatan sendiri (prinsip LIFO) dengan 5 operasi wajib: `push`, `pop`, `peek`, `is_empty`, dan `size`.
- **U2: Rekam Aksi Otomatis** — Merekam entri aksi secara otomatis ke stack melalui fungsi `rekam_undo()` setiap kali F1 (Tambah), F4 (Update Status), atau F6 (Hapus) berhasil mengubah data.
- **U3: Undo Aksi Terakhir (Menu 10)** — Membatalkan satu aksi paling baru di puncak stack dan mengembalikan data reservasi seperti semula, termasuk posisi indeks data yang dihapus.
- **U4: Catat Undo ke Riwayat** — Mencatat setiap proses Undo yang berhasil ke dalam Doubly Linked List riwayat sebagai aksi `UNDO` dengan atribut `aksi_dibatalkan`.
- **U5: Lihat Aksi Terakhir (Menu 11)** — Menampilkan jumlah aksi yang bisa dibatalkan dan detail aksi teratas menggunakan operasi `peek()` tanpa mengubah isi stack.

### Pembagian Tugas Tahap 3

- Pembuatan struktur `Stack` & fitur dasar Undo (`undo.py` - U1, U3, U5): _(Yosepius Richard Simu)_
- Integrasi perekaman otomatis (U2), pencatatan riwayat Undo (U4), pengujian, & update `README.md`: _(Yohanes Ananto P)_

### Tahap 4: Waiting List dengan Queue

Tahap 4 menambahkan **waiting list**: setiap slot (kombinasi detail meja dan tanggal) punya kapasitas. Jika slot penuh, pemesan baru masuk daftar tunggu, dan saat ada tempat kosong, pemesan yang **paling lama menunggu** dinaikkan lebih dulu menjadi reservasi Aktif. Struktur data yang dipakai adalah **Queue** (FIFO), satu antrean untuk setiap slot.

**KUOTA_SLOT = 1** (konstanta di `antrean.py`): satu meja hanya boleh dipegang satu pemesan per tanggal. Reservasi berstatus Aktif atau Selesai menempati slot, sedangkan Dibatalkan tidak.

### Fitur Tahap 4

- **Q1: Modul Queue dan Waiting List per Slot (`antrean.py`)** — `class Queue` buatan sendiri (wadah `collections.deque`) dengan `enqueue`, `dequeue`, `front`, `is_empty`, `size`, dan `to_list` untuk tampilan, ditambah fungsi bantu slot (`hitung_penghuni`, `slot_penuh`, `slot_tersedia`).
- **Q2: Pemeriksaan Slot pada F1** — F1 menolak slot yang penuh atau yang masih punya waiting list, lalu mengarahkan admin ke menu Daftar waiting list. Penolakan tidak merekam undo dan tidak mencatat riwayat.
- **Q3: Daftar Waiting List (Menu 12)** — mendaftarkan pemesan ke waiting list untuk slot yang tidak tersedia. Kode reservasi tidak ditanyakan.
- **Q4: Naikkan dari Waiting List (Menu 13)** — melihat pemesan terdepan dengan `front()`, lalu admin memilih `y` (naikkan), `t` (tidak jadi), atau `n` (kembali). Kode reservasi baru divalidasi sebelum `dequeue()`.
- **Q5: Catat Riwayat dan Kosongkan Stack Undo** — setiap proses naik yang berhasil dicatat sebagai aksi `WAITING_NAIK`, lalu stack undo dikosongkan lewat `Stack.clear()`.
- **Q6: Lihat Waiting List (Menu 14)** — menampilkan waiting list per slot dari yang paling lama menunggu, tanpa mengubah isi antrean.

### Perubahan pada Tahap Sebelumnya

- **F1 (`fitur/tambah_reservasi_baru.py`)** — ditambah pemeriksaan slot di akhir validasi, dan proses penyimpanan dipisah menjadi fungsi inti `tambah_reservasi_inti()` yang juga dipakai Q4.
- **Riwayat (`riwayat.py`)** — ringkasan R2 menambah hitungan `WAITING_NAIK`.
- **Undo (`undo.py`)** — `Stack` mendapat method `clear()` dan ada fungsi `kosongkan_undo()`.
- **Menu (`main.py`)** — ditambah menu 12, 13, dan 14.

### Pembagian Tugas Tahap 4

- Q1 (`antrean.py`): _(Stevanus Noel Shanata)_
- Q2 (pemeriksaan slot di F1): _(Stevanus Noel Shanata)_
- Q3 (`fitur/daftar_waiting_list.py`): _(Stevanus Noel Shanata)_
- Q4 dan Q5 (`fitur/naikkan_waiting_list.py`): _(Stevanus Noel Shanata)_
- Q6 (`fitur/lihat_waiting_list.py`): _(Stevanus Noel Shanata)_
- Pengujian (`uji_tahap4.py`) dan update `README.md`: _(Stevanus Noel Shanata)_

### Cara Menjalankan Pengujian Tahap 4

Jalankan dari folder utama proyek:

python uji_tahap4.py

Skrip ini menjalankan enam uji wajib (a sampai f) dan contoh alur lengkap dari Addendum 4.