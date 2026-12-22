"""Menu aplikasi CampusLogix."""
import csv
import re

from campus_logix import CampusLogix
from paket import Paket
from uji_performa import uji_performa
from visualisasi import tampilkan_graf


def bandingkan_bfs_dfs(app):
    awal = input(f"Gedung awal {list(app.gedung)}: ").strip().upper()
    tujuan = input(f"Gedung tujuan {list(app.gedung)}: ").strip().upper()
    if awal not in app.gedung or tujuan not in app.gedung:
        print("Kode gedung salah.")
        return
    hasil = {}
    for nama, fungsi in (("BFS", app.graf.bfs), ("DFS", app.graf.dfs)):
        rute, urutan = fungsi(awal, tujuan)
        print(f"\n[{nama}]")
        print("Urutan kunjungan :", " -> ".join(urutan), f"({len(urutan)} gedung)")
        if rute:
            jarak = app.graf.jarak_rute(rute)
            hasil[nama] = (len(rute) - 1, jarak)
            print("Rute             :", app.nama_rute(rute))
            print(f"Jumlah jalur     : {len(rute) - 1}, jarak {jarak} m")
        else:
            print("Tidak ada rute.")
    if len(hasil) == 2:
        b, d = hasil["BFS"], hasil["DFS"]
        print(f"\nBFS: {b[0]} jalur, {b[1]} m  |  DFS: {d[0]} jalur, {d[1]} m")
        print("BFS memberi jumlah jalur lebih sedikit." if b[0] < d[0]
              else "Kedua metode memberi jumlah jalur yang sama.")


def menu():
    app = CampusLogix()
    app.muat_data()
    while True:
        print("\n=== CampusLogix ===\n1. Tambah paket\n2. Lacak paket\n3. Antar paket (resi)"
              "\n4. Antar antrean berikutnya\n5. Hapus/batalkan paket\n6. Inspeksi jalur (DFS)"
              "\n7. Riwayat\n8. Uji performa\n9. Ubah status\n10. Bandingkan BFS & DFS\n11. Tampilkan peta\n0. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "0":
            break
        elif pilih == "1":
            resi = input("Resi (format PKG-2026-XXXX): ").strip().upper()
            if not re.fullmatch(r"PKG-2026-[0-9]{4}", resi):
                print("Format resi salah. Contoh: PKG-2026-8841")
                continue
            pengirim, penerima = input("Pengirim: "), input("Penerima: ")
            tujuan = input(f"Kode gedung {list(app.gedung)}: ").strip().upper()
            try:
                berat = float(input("Berat (kg): "))
            except ValueError:
                print("Berat harus angka.")
                continue
            if not resi or tujuan not in app.gedung or app.paket.search(resi):
                print("Gagal: resi kosong/sudah ada atau kode gedung salah.")
                continue
            app.tambah_paket(Paket(resi, pengirim, penerima, tujuan, berat))
            print("Paket ditambahkan.")
        elif pilih == "2":
            print(app.paket.search(input("Resi: ").strip().upper()) or "Tidak ditemukan.")
        elif pilih == "3":
            app.antar(input("Resi: ").strip().upper())
        elif pilih == "4":
            app.proses_antrean()
        elif pilih == "5":
            ok = app.hapus_paket(input("Resi: ").strip().upper())
            print("Dihapus." if ok else "Tidak ditemukan.")
        elif pilih == "6":
            awal = input("Kode gedung awal: ").strip().upper()
            if awal in app.graf.adj:
                print(app.nama_rute(app.graf.dfs(awal)[1]))
            else:
                print("Kode salah.")
        elif pilih == "7":
            print(*app.riwayat, sep="\n") if app.riwayat else print("Belum ada.")
        elif pilih == "8":
            with open("paket.csv", newline="") as f:
                resi = [r["resi"] for r in csv.DictReader(f)]
            for baris in uji_performa(resi):
                print("%s: m=%d alpha=%.3f collision=%d rantai=%d cari=%.3f us" % baris)
        elif pilih == "9":
            p = app.paket.search(input("Resi: ").strip().upper())
            if not p:
                print("Tidak ditemukan.")
                continue
            status = input("Status baru: ").strip()
            if status:
                p.status = status
                app.simpan_data()
                print("Status diubah.")
            else:
                print("Status tidak boleh kosong.")
        elif pilih == "10":
            bandingkan_bfs_dfs(app)
        elif pilih == "11":
            resi = input("Resi (kosongkan untuk peta saja): ").strip().upper()
            rute = None
            if resi:
                p = app.paket.search(resi)
                if not p:
                    print("Tidak ditemukan.")
                    continue
                rute = app.graf.bfs(app.POS, p.gedung_tujuan)[0]
                print("Rute:", app.nama_rute(rute))
            print("Tutup jendela peta untuk kembali ke menu.")
            tampilkan_graf(app, rute)
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    menu()