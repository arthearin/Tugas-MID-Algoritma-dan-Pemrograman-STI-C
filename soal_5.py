# Soal 5 - Arsip Peserta Praktikum

# Masukan (ganti sesuai data uji A atau B)
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

nama_file = "peserta_praktikum.txt"

# Susun teks awal: satu nama per baris, termasuk \n setelah nama terakhir
teks_awal = "\n".join(peserta_awal) + "\n"

# Mode w: tulis tiga nama awal (isi lama ditimpa)
with open(nama_file, "w", encoding="utf-8") as f:
    f.write(teks_awal)

# Mode a: tambahkan satu nama di akhir
with open(nama_file, "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

# Mode r: baca seluruh isi file dan tampilkan
with open(nama_file, "r", encoding="utf-8") as f:
    isi = f.read()

print(isi, end="")
