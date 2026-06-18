print("=== Program Menu ===")
print("1. Tampilkan Biodata")
print("2. Operasi Aritmatika")
print("3. Cari Angka Terbesar")

pilihan = input("\nInput Number : ")

if pilihan == "1":
    print("\n=== Biodata ===")
    print("Nama     : Budi Santoso")
    print("NIM      : 123456789")
    print("Jurusan  : Sistem Informasi")
    print("Kampus   : Universitas Hasyim Asy'ari (UNHASY)")

elif pilihan == "2":
    print("\n=== Operasi Aritmatika ===")
    a = float(input("Masukkan angka pertama: "))
    b = float(input("Masukkan angka kedua: "))
    print("Hasil penjumlahan:", a + b)
    print("Hasil pengurangan:", a - b)
    print("Hasil perkalian  :", a * b)
    if b != 0:
        print("Hasil pembagian  :", a / b)
    else:
        print("Tidak bisa dibagi dengan nol.")

elif pilihan == "3":
    print("\n=== Cari Angka Terbesar ===")
    x = float(input("Masukkan angka pertama: "))
    y = float(input("Masukkan angka kedua: "))
    z = float(input("Masukkan angka ketiga: "))
    terbesar = max(x, y, z)
    print("Angka terbesar adalah:", terbesar)

else:
    print("\nPilihan tidak valid. Silakan coba lagi.")
