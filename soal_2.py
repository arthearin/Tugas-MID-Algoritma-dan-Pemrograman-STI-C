# Soal 2 - Nota Pembelian Paket Praktikum

# Masukan (ganti sesuai data uji A, B, atau C)
produk = ("Paket Kabel", 25000)     # tuple (nama, harga)
jumlah = 6

# Proses
nama, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

# Keluaran: nama rata kiri, angka rata kanan, nominal 2 desimal
print(f"{'Paket':<10}: {nama}")
print(f"{'Jumlah':<10}: {jumlah:>12}")
print(f"{'Harga':<10}: {harga:>12,.2f}")
print(f"{'Subtotal':<10}: {subtotal:>12,.2f}")
print(f"{'Diskon':<10}: {diskon:>12,.2f}")
print(f"{'Bayar':<10}: {bayar:>12,.2f}")
