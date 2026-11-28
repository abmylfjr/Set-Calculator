
import tkinter as tk
from tkinter import messagebox

def baca_himpunan(teks):
    if not teks.strip():
        raise ValueError("Input himpunan tidak boleh kosong.")

    return set(map(int, teks.split(",")))


def tampilkan_hasil(operasi):
    try:
        A = baca_himpunan(input_a.get())
        B = baca_himpunan(input_b.get())
        U = baca_himpunan(input_u.get())

        if not A.issubset(U) or not B.issubset(U):
            raise ValueError(
                "Anggota A dan B harus termasuk dalam semesta U."
            )

        if operasi == "Union":
            hasil = A | B

        elif operasi == "Intersection":
            hasil = A & B

        elif operasi == "A - B":
            hasil = A - B

        elif operasi == "B - A":
            hasil = B - A

        elif operasi == "Symmetric Difference":
            hasil = A ^ B

        elif operasi == "Complement A":
            hasil = U - A

        elif operasi == "Complement B":
            hasil = U - B

        hasil_urut = sorted(hasil)

        output.config(
            text=f"Hasil {operasi}:\n{hasil_urut}"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


# =====================================
# FUNGSI RESET
# =====================================

def reset():
    input_a.delete(0, tk.END)
    input_b.delete(0, tk.END)
    input_u.delete(0, tk.END)
    output.config(text="Hasil akan muncul di sini.")


# =====================================
# MEMBUAT JENDELA APLIKASI
# =====================================

window = tk.Tk()
window.title("Set Calculator")
window.geometry("480x600")
window.configure(bg="#1e1e2e")
window.resizable(False, False)


# =====================================
# JUDUL
# =====================================

judul = tk.Label(
    window,
    text="SET CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#1e1e2e",
    fg="white"
)
judul.pack(pady=20)


# =====================================
# INPUT HIMPUNAN
# =====================================

def buat_input(label):
    tk.Label(
        window,
        text=label,
        font=("Arial", 11, "bold"),
        bg="#1e1e2e",
        fg="white"
    ).pack(pady=(10, 3))

    entry = tk.Entry(
        window,
        font=("Arial", 12),
        width=35,
        justify="center"
    )
    entry.pack(ipady=6)

    return entry


input_a = buat_input("Himpunan A (contoh: 1,2,3,4)")
input_b = buat_input("Himpunan B (contoh: 3,4,5,6)")
input_u = buat_input("Semesta U (contoh: 1,2,3,4,5,6,7)")


# =====================================
# TOMBOL OPERASI
# =====================================

tk.Label(
    window,
    text="PILIH OPERASI",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white"
).pack(pady=15)


frame = tk.Frame(window, bg="#1e1e2e")
frame.pack()

operasi = [
    "Union",
    "Intersection",
    "A - B",
    "B - A",
    "Symmetric Difference",
    "Complement A",
    "Complement B"
]

for i, nama in enumerate(operasi):
    tombol = tk.Button(
        frame,
        text=nama,
        width=20,
        font=("Arial", 10),
        bg="#45475a",
        fg="white",
        activebackground="#89b4fa",
        command=lambda op=nama: tampilkan_hasil(op)
    )
    tombol.grid(
        row=i // 2,
        column=i % 2,
        padx=5,
        pady=5
    )


# =====================================
# HASIL PERHITUNGAN
# =====================================

output = tk.Label(
    window,
    text="Hasil akan muncul di sini.",
    font=("Arial", 12),
    bg="#313244",
    fg="#a6e3a1",
    width=42,
    height=4,
    wraplength=390
)
output.pack(pady=20)


# =====================================
# TOMBOL RESET
# =====================================

tk.Button(
    window,
    text="RESET",
    font=("Arial", 11, "bold"),
    bg="#f38ba8",
    fg="#1e1e2e",
    width=15,
    command=reset
).pack(pady=5)


# =====================================
# MENJALANKAN APLIKASI
# =====================================

window.mainloop()
