"""
Fitur: Q6 Lihat Waiting List (Tahap 4)
Menampilkan seluruh waiting list per slot, berurutan dari yang paling lama menunggu.
"""

from antrean import waiting_list, hitung_penghuni, KUOTA_SLOT


def lihat_waiting_list(daftar_reservasi: list) -> None:
    ada_data = False

    for antrean in waiting_list.values():
        # Slot yang antreannya sudah kosong tidak ditampilkan.
        if antrean.is_empty():
            continue
        ada_data = True

        # Tabel diambil dari to_list() (salinan), "Berikutnya" dari front().
        # Tidak ada dequeue() di sini, jadi antrean tidak berubah.
        isi = antrean.to_list()
        depan = antrean.front()
        detail = depan["detail"]
        tanggal = depan["tanggal"]

        print(
            f"\nSlot: {detail} pada {tanggal} (kuota {KUOTA_SLOT}, "
            f"terisi {hitung_penghuni(daftar_reservasi, detail, tanggal)}, "
            f"menunggu {antrean.size()})"
        )
        print("-" * 60)
        print(f"{'Posisi':<8} {'No. Waiting':<12} {'Nama Pemesan':<22} {'Jenis':<10}")
        print("-" * 60)
        for posisi, pemesan in enumerate(isi, start=1):
            print(
                f"{posisi:<8} {pemesan['no_waiting']:<12} "
                f"{pemesan['nama_pemesan']:<22} {pemesan['jenis']:<10}"
            )
        print("-" * 60)
        print(f"Berikutnya: {depan['nama_pemesan']}.")

    if not ada_data:
        print("Belum ada waiting list.")
