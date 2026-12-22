"""Integrasi Hash Table, Graph, dan Queue."""
import csv
import os

from antrean import Queue
from graph import Graph
from hash_table import HashTable
from paket import Paket


class CampusLogix:
    POS = "A"

    def __init__(self):
        self.paket = HashTable()
        self.graf = Graph()
        self.antrean = Queue()
        self.riwayat = []          # dynamic array sebagai log
        self.gedung = {}

    def muat_data(self, f_gedung="gedung.csv", f_jalur="jalur.csv", f_paket="paket.csv"):
        with open(f_gedung, newline="") as f:
            for r in csv.DictReader(f):
                self.gedung[r["kode"]] = r["nama"]
        with open(f_jalur, newline="") as f:
            for r in csv.DictReader(f):
                self.graf.tambah_edge(r["asal"], r["tujuan"], int(r["jarak_m"]))
        with open(f_paket, newline="") as f:
            for r in csv.DictReader(f):
                p = Paket(r["resi"], r["pengirim"], r["penerima"],
                          r["gedung_tujuan"], float(r["berat_kg"]), r["status"])
                self.paket.insert(p.resi, p)
                self.antrean.enqueue(p.resi)
        self.f_paket = f_paket

    def tambah_paket(self, p):
        self.paket.insert(p.resi, p)
        self.antrean.enqueue(p.resi)
        self.simpan_data()

    def hapus_paket(self, resi):
        berhasil = self.paket.delete(resi)
        if berhasil:
            self.simpan_data()
        return berhasil

    def simpan_data(self):
        """Tulis semua paket ke CSV sesuai urutan antrean."""
        sementara = self.f_paket + ".tmp"
        with open(sementara, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["resi", "pengirim", "penerima", "gedung_tujuan", "berat_kg", "status"])
            sudah, node = set(), self.antrean.depan
            urutan = []
            while node:
                urutan.append(node.value)
                node = node.next
            for n in self.paket.tabel:          # paket yang sudah keluar antrean tetapi belum dihapus
                while n:
                    urutan.append(n.key)
                    n = n.next
            for resi in urutan:
                p = self.paket.search(resi)
                if p and resi not in sudah:
                    sudah.add(resi)
                    w.writerow([p.resi, p.pengirim, p.penerima, p.gedung_tujuan, p.berat, p.status])
        os.replace(sementara, self.f_paket)

    def nama_rute(self, rute):
        return " -> ".join(self.gedung[k] for k in rute)

    def antar(self, resi):
        p = self.paket.search(resi)
        if not p:
            print(f"Resi {resi} tidak ditemukan.")
            return False
        print(f"Ketemu di indeks {self.paket._hash(resi)}: {p.penerima}, "
              f"tujuan {self.gedung[p.gedung_tujuan]}, {p.berat} kg")
        rute, _ = self.graf.bfs(self.POS, p.gedung_tujuan)
        if not rute:
            print("Tidak ada rute ke gedung tujuan.")
            return False
        print(f"Rute: {self.nama_rute(rute)} ({self.graf.jarak_rute(rute)} m)")
        p.status = "Terkirim"
        self.riwayat.append((resi, p.gedung_tujuan, p.status))
        self.hapus_paket(resi)
        print(f"Paket {resi} dihapus dari Hash Table.")
        return True

    def proses_antrean(self):
        """Antar satu paket terdepan (lewati yang sudah dihapus)."""
        while not self.antrean.kosong():
            resi = self.antrean.dequeue()
            if self.paket.search(resi):
                return self.antar(resi)
        print("Antrean kosong.")
        return False

    
