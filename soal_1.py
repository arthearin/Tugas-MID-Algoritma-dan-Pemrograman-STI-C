# Masukan
nama = "  najwa raira  "
nim = "22615096"
kelas = " sti-c "

# Proses
nama = nama.strip().title()
kelas = kelas.strip().upper()
kode = kelas + "-" + nim[-3:]

# Keluaran (label sejajar)
print(f"{'Nama':<6}: {nama}")
print(f"{'NIM':<6}: {nim}")
print(f"{'Kelas':<6}: {kelas}")
print(f"{'Kode':<6}: {kode}")