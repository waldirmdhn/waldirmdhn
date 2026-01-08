def cetak_pola(baris):
    # Menggunakan perulangan untuk mencetak pola sesuai jumlah baris
    for i in range(1, baris + 1):
        # Mencetak bintang (*) sebanyak i pada setiap baris
        print("*" * i)

# Meminta input dari pengguna
try:
    jumlah_baris = int(input("Masukkan jumlah baris: "))
    # Memanggil fungsi cetak_pola
    cetak_pola(jumlah_baris)
except ValueError:
    print("Harap masukkan angka yang valid.")