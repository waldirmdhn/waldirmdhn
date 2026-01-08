def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0
    jam_normal = 8
    tarif_lembur = 1.5 * tarif_per_jam

    # Gunakan perulangan untuk menghitung total gaji (asumsi jam kerja sama setiap hari)
    for i in range(hari_kerja):
        if jam_kerja_per_hari > jam_normal:
            lembur = jam_kerja_per_hari - jam_normal
            gaji_hari_ini = (jam_normal * tarif_per_jam) + (lembur * tarif_lembur)
        else:
            gaji_hari_ini = jam_kerja_per_hari * tarif_per_jam
        
        total_gaji += gaji_hari_ini
    
    return total_gaji

# Input dari pengguna
print("=== Program Hitung Gaji Bulanan ===")
tarif = float(input("Masukkan tarif gaji per jam: "))
hari = int(input("Masukkan jumlah hari kerja dalam sebulan: "))
jam_harian = float(input("Masukkan jam kerja per hari: "))

# Memanggil fungsi dan cetak total gaji bulanan
gaji_akhir = hitung_gaji(tarif, jam_harian, hari)

print("-" * 35)
print(f"Total Gaji Bulanan: Rp {gaji_akhir:,.2f}")
print("-" * 35)