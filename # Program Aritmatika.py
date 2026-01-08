# Definisi empat fungsi utama
def tambah(a, b): return a + b
def kurang(a, b): return a - b
def kali(a, b): return a * b
def bagi(a, b):
    # Menangani pembagian dengan nol
    if b == 0:
        return "Kesalahan: Pembagian dengan nol!"
    return a / b

#  Program Aritmatika
angka1 = float(input("Masukkan angka pertama: "))
angka2 = float(input("Masukkan angka kedua: "))

# Penjumlahan
hasil_tambah = angka1 + angka2
# Pengurangan
hasil_kurang = angka1 - angka2
# Perkalian
hasil_kali = angka1 * angka2
# Pembagian
hasil_bagi = angka1 / angka2

print(f"Angka 1: {angka1}, Angka 2: {angka2}")
print(f"Hasil Penjumlahan: {hasil_tambah}")
print(f"Hasil Pembagian: {hasil_bagi}")
print(f"Hasil Perkalian: {hasil_kali}")
print(f"Hasil Pengurangan: {hasil_kurang}")