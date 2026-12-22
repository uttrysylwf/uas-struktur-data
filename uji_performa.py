"""Pengujian performa Hash Table."""
import time

from hash_table import HashTable


def uji_performa(daftar_resi, ulang=2000):
    hasil = []
    for label, auto in (("Tanpa resizing", False), ("Dengan resizing", True)):
        ht = HashTable(auto_resize=auto)
        for r in daftar_resi:
            ht.insert(r, r)
        terbaik = float("inf")
        for _ in range(5):
            t = time.perf_counter()
            for _ in range(ulang // 5):
                for r in daftar_resi:
                    ht.search(r)
            terbaik = min(terbaik, time.perf_counter() - t)
        us = terbaik / (ulang // 5 * len(daftar_resi)) * 1e6
        hasil.append((label, ht.kapasitas, round(ht.load_factor(), 3),
                      ht.jumlah_collision(), ht.rantai_terpanjang(), round(us, 3)))
    return hasil
