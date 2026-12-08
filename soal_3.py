# Soal 3 - Rekap Nilai Praktikum

# Masukan (ganti sesuai data uji A atau B)
data = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]

# Proses + keluaran: satu loop untuk semua tuple
total = 0
print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>8}")
print("-" * 34)

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>8.2f}")

rata = total / len(data)
print("-" * 34)
print(f"{'Rata-rata nilai akhir':<26}{rata:>8.2f}")
