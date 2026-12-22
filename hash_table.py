"""Hash Table dengan separate chaining dan resizing."""
from node import Node


class HashTable:
    def __init__(self, kapasitas=17, batas_alpha=0.75, auto_resize=True):
        self.kapasitas = kapasitas
        self.batas_alpha = batas_alpha
        self.auto_resize = auto_resize
        self.tabel = [None] * kapasitas
        self.jumlah = 0

    def _hash(self, key):
        """Polynomial rolling hash (basis 31) atas seluruh karakter resi."""
        h = 0
        for ch in key:
            h = (h * 31 + ord(ch)) % 1_000_000_007
        return h % self.kapasitas

    # --- collision handling: separate chaining ---
    def _cari_node(self, key):
        node = self.tabel[self._hash(key)]
        while node:
            if node.key == key:
                return node
            node = node.next
        return None

    def _sisip_depan(self, key, value):
        i = self._hash(key)
        self.tabel[i] = Node(key, value, self.tabel[i])

    def insert(self, key, value):
        node = self._cari_node(key)
        if node:                      # resi sudah ada: perbarui
            node.value = value
            return
        self._sisip_depan(key, value)
        self.jumlah += 1
        if self.auto_resize and self.load_factor() > self.batas_alpha:
            self._resize()

    def search(self, key):
        node = self._cari_node(key)
        return node.value if node else None

    def delete(self, key):
        i = self._hash(key)
        node, sebelum = self.tabel[i], None
        while node:
            if node.key == key:
                if sebelum:
                    sebelum.next = node.next
                else:
                    self.tabel[i] = node.next
                self.jumlah -= 1
                return True
            sebelum, node = node, node.next
        return False

    # --- load factor dan resizing ---
    def load_factor(self):
        return self.jumlah / self.kapasitas

    def _prima_berikutnya(self, n):
        while n < 2 or any(n % d == 0 for d in range(2, int(n ** 0.5) + 1)):
            n += 1
        return n

    def _resize(self):
        self._rehash(self._prima_berikutnya(self.kapasitas * 2))

    def _rehash(self, kapasitas_baru):
        lama = self.tabel
        self.kapasitas = kapasitas_baru
        self.tabel = [None] * kapasitas_baru
        for node in lama:
            while node:
                self._sisip_depan(node.key, node.value)
                node = node.next

    def jumlah_collision(self):
        """Banyaknya data yang menempati slot yang sudah terisi."""
        terisi = sum(1 for n in self.tabel if n)
        return self.jumlah - terisi

    def rantai_terpanjang(self):
        terpanjang = 0
        for node in self.tabel:
            panjang = 0
            while node:
                panjang, node = panjang + 1, node.next
            terpanjang = max(terpanjang, panjang)
        return terpanjang
