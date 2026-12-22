"""Visualisasi graf kampus dengan Tkinter."""
import tkinter as tk

# posisi (x, y) tiap gedung di layar
POSISI = {
    "A": (72, 277), "B": (216, 172), "C": (216, 381), "D": (359, 277),
    "E": (359, 465), "F": (503, 381), "G": (359, 68), "H": (531, 109),
    "I": (666, 277), "J": (72, 47), "K": (723, 89), "L": (723, 434),
}


def tampilkan_graf(app, rute=None):
    """Gambar semua gedung dan jalur. Jalur pada rute diberi warna merah."""
    rute = rute or []
    jalur_rute = {frozenset(e) for e in zip(rute, rute[1:])}

    jendela = tk.Tk()
    jendela.title("Peta Kampus - CampusLogix")
    kanvas = tk.Canvas(jendela, width=800, height=530, bg="white")
    kanvas.pack()

    # jalur digambar dulu supaya berada di bawah lingkaran gedung
    for u, tetangga in app.graf.adj.items():
        for v, jarak in tetangga:
            if u > v:           # graf tak berarah: cukup digambar sekali
                continue
            (x1, y1), (x2, y2) = POSISI[u], POSISI[v]
            dipakai = frozenset((u, v)) in jalur_rute
            kanvas.create_line(x1, y1, x2, y2,
                               fill="red" if dipakai else "gray",
                               width=4 if dipakai else 2)
            # geser label D-F supaya tidak tertimpa label E-H di persilangan
            t = 0.7 if u + v == "DF" else 0.4
            tx, ty = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            kotak = kanvas.create_rectangle(tx - 13, ty - 8, tx + 13, ty + 8,
                                            fill="white", outline="")
            kanvas.tag_raise(kanvas.create_text(tx, ty, text=jarak, fill="black"), kotak)

    for kode, (x, y) in POSISI.items():
        if kode not in app.gedung:
            continue
        warna = "orange" if kode == app.POS else "salmon" if kode in rute else "light blue"
        kanvas.create_oval(x - 16, y - 16, x + 16, y + 16, fill=warna, outline="")
        kanvas.create_text(x, y, text=kode, fill="black", font=("Arial", 11, "bold"))
        kanvas.create_text(x, y + 28, text=app.gedung[kode], fill="black", font=("Arial", 9))

    jendela.mainloop()
