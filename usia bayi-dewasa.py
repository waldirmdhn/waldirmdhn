# 1. Gunakan input() untuk menerima data
usia = int(input("Masukkan usia Anda: "))

# 2. Gunakan percabangan (if-elif-else) untuk menentukan kategori
if 0 <= usia <= 5:
    kategori = "Balita"
elif 6 <= usia <= 12:
    kategori = "Anak-anak"
elif 13 <= usia <= 17:
    kategori = "Remaja"
elif 18 <= usia <= 59:
    kategori = "Dewasa"
elif usia >= 60:
    kategori = "Lansia"
else:
    kategori = "Input tidak valid"

# 3. Cetak hasil kategori
print(f"Kategori usia Anda: {kategori}")