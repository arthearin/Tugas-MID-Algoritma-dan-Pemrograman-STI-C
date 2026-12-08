# Soal 4 - Antrean Konsultasi Mahasiswa

# Masukan (ganti sesuai data uji A atau B)
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

# Proses (urutan sesuai flowchart)
antrean.append(nama_baru)            # tambah di belakang
antrean.insert(0, nama_prioritas)    # sisipkan di depan
dilayani = antrean.pop(0)            # layani orang pertama

# Keluaran
print("Dilayani       :", dilayani)
print("Sisa antrean   :", antrean)
print("Jumlah tersisa :", len(antrean))
print("Dua terdepan   :", antrean[:2])