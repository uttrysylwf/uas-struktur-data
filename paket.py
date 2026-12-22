"""Data satu paket."""


class Paket:
    def __init__(self, resi, pengirim, penerima, gedung_tujuan, berat, status="Menunggu"):
        self.resi = resi
        self.pengirim = pengirim
        self.penerima = penerima
        self.gedung_tujuan = gedung_tujuan
        self.berat = berat
        self.status = status

    def __str__(self):
        return (f"Resi: {self.resi} | Pengirim: {self.pengirim} | Penerima: {self.penerima} | "
                f"Tujuan: {self.gedung_tujuan} | Berat: {self.berat} kg | Status: {self.status}")
