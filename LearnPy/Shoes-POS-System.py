import datetime, os, time, json, sys

with open("database.json", "r", encoding="utf-8") as f:
    sepatu = json.load(f)

def typing(text, speed=0.05): #function untuk animasi typing pada terminal
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

                   #List Of Dictionary/Data sepatu
sepatu = {
                        #Sepatu Nike
    'nike': [
        {   'nama': 'Nike Air Force 1 ’07',
            'harga': 1699000,
            'varian': [
                   {'warna': 'White/Gum Light Brown', 'stok': 50},
                   {'warna': 'White/Burgundy Crush', 'stok': 60},
                   {'warna': 'White/Hyper Royal', 'stok': 45}
               ]
        },
        {   'nama': 'Nike Dunk Low',
            'harga': 1549000,
            'varian': [
                {'warna': 'White/Lt Smoke', 'stok': 55},
                {'warna': 'Grey/White', 'stok': 65},
                {'warna': 'White/Black', 'stok': 50}
            ]
        },
        {   'nama': 'Nike Air Max 270',
            'harga': 1999000,
            'varian': [
                {'warna': 'White colorway', 'stok': 60},
                {'warna': 'React', 'stok': 40},
                {'warna': 'Original', 'stok': 50}
            ]
        },
        {   'nama': 'Nike Blazer Mid ’77 Vintage',
            'harga': 1799000,
            'varian': [
                {'warna': 'White/Black', 'stok': 80},
                {'warna': 'Black/White', 'stok': 75},
                {'warna': 'White/Green', 'stok': 60}
            ]
        },
        {   'nama': 'Nike Cortez',
            'harga': 1299000,
            'varian': [
                {'warna': 'Black', 'stok': 55},
                {'warna': 'Red', 'stok': 65},
                {'warna': 'Blue', 'stok': 75}
            ]
        }
    ],
                        #Sepatu Adidas
    'adidas': [
        {   'nama': 'Adidas Samba OG',
            'harga': 1540000,
            'varian': [
                   {'warna': 'Cloud White/Wonder Clay', 'stok': 50},
                   {'warna': 'Black/Yellow/Gold', 'stok': 60},
                   {'warna': 'Crystal White', 'stok': 45}
               ]
        },
        {   'nama': 'Adidas Superstar 2',
            'harga': 1700000,
            'varian': [
                {'warna': 'Core Black/Matte Silver', 'stok': 55},
                {'warna': 'White/Grey Six', 'stok': 65},
                {'warna': 'Cloud White/Crystal White', 'stok': 50}
            ]
        },
        {   'nama': 'Adidas Gazelle',
            'harga': 1700000,
            'varian': [
                {'warna': 'Black', 'stok': 60},
                {'warna': 'White', 'stok': 40},
                {'warna': 'Wonder Clay', 'stok': 50}
            ]
        },
        {   'nama': 'Adidas Stan Smith',
            'harga': 1080000,
            'varian': [
                {'warna': 'Cloud White/Green', 'stok': 80},
                {'warna': 'Cloud White/Off White/Scarlet', 'stok': 75},
                {'warna': 'Dark Blue/Navy Blue', 'stok': 60}
            ]
        },
        {   'nama': 'Adidas Handball Spezial',
            'harga': 1170000,
            'varian': [
                {'warna': 'Brown', 'stok': 55},
            ]
        }
    ],
                    #Sepatu Puma
    'puma': [
        {   'nama': 'Puma Suede Classic 21',
            'harga': 1400000,
            'varian': [
                   {'warna': 'High Risk Red', 'stok': 50},
                   {'warna': 'Core Black/White', 'stok': 60},
                   {'warna': 'Dark Myrtle', 'stok': 45}
               ]
        },
        {   'nama': 'Puma Smash V2',
            'harga': 900000,
            'varian': [
                {'warna': 'White/Green Illusion', 'stok': 55},
                {'warna': 'White/Passionfruit', 'stok': 65},
                {'warna': 'Black/White', 'stok': 50}
            ]
        },
        {   'nama': 'Puma Future Rider Play On',
            'harga': 800000,
            'varian': [
                {'warna': 'Puma White', 'stok': 60},
                {'warna': 'Multi-Colour', 'stok': 80}
            ]
        },
        {   'nama': 'Puma Palermo',
            'harga': 1700000,
            'varian': [
                {'warna': 'Hyperlink Blue', 'stok': 80},
                {'warna': 'Black/Frosted Ivory', 'stok': 75},
                {'warna': 'White/Green', 'stok': 60}
            ]
        },
        {   'nama': 'Puma Club 2 Era',
            'harga': 1200000,
            'varian': [
                {'warna': 'White/White', 'stok': 55},
                {'warna': 'White/Black', 'stok': 65},
                {'warna': 'suede-toned', 'stok': 75}
            ]
        }
    ],
                    #Sepatu New Balance
    'new balance': [
        {   'nama': 'New Balance 1906R',
            'harga': 2599000,
            'varian': [
                   {'warna': 'White/Black', 'stok': 50}
            ]
        },
        {   'nama': 'New Balance 574 v3',
            'harga': 1499000,
            'varian': [
                {'warna': 'White', 'stok': 55}
            ]
        },
        {   'nama': 'New Balance 327',
            'harga': 1799000,
            'varian': [
                {'warna': 'Grey/White', 'stok': 60}
            ]
        },
        {   'nama': 'New Balance 530',
            'harga': 1189000,
            'varian': [
                {'warna': 'White', 'stok': 80}
            ]
        },
        {   'nama': 'New Balance MR530',          
            'harga': 1699000,
            'varian': [
                {'warna': 'Opsional', 'stok': 55}
            ]
        }
    ],
}

#Tampilan awal menu utama
while True:
    clear()
    print('''
    __________________________________
    |Selamat Datang di Einnan Shop   |
      =============//================
    |Distributor Sepatu Brand Ternama|
    |________________________________|
        ''')

    while True:
        user = input("Masukkan Nama Anda untuk Regestrasi : ")

        if user.strip() != "":
            typing(f"\nHai {user}, Selamat datang di Einnan Shop :D\n", 0.02)
            time.sleep(1)
            break
        else:
            print("\nNama tidak boleh kosong! \nCoba lagi.\n")

    # ====== MENU UTAMA ======
    keranjang = []  # array untuk menyimpan belanjaan

    while True:
        clear()
        print("""
    ===========================================
                    MENU UTAMA
    ===========================================
    [1] Lihat Brand Sepatu
    [2] Lihat Keranjang
    [3] Checkout
    [4] Keluar
    ___________________________________________
    """)

        pilihan = input("Silahkan pilih menu : ")

        if pilihan == "1":
            while True:
                clear()
                exit = False
                #Menu Utama Brand Sepatu 
                print("==============================")
                print("      PILIH BRAND SEPATU      ")
                print("==============================")
                for nmr, merk in enumerate(sepatu.keys(), start=1):
                    print(f"[{nmr}] {merk.title()}")
                print('\nKetik (x) untuk kembali ke menu utama')
                print('-------------------------------------')

                pilih_brand = input("Masukkan nomor brand : ") #<<<<
                list_brand = list(sepatu.keys())

                if pilih_brand == "x":
                    typing("\nKembali ke menu Utama...\n",0.02)
                    time.sleep(0.7)
                    break
                else:
                    if not pilih_brand.isdigit() or not (1 <= int(pilih_brand) <= len(list_brand)):
                        typing("\nPilihan Anda Tidak Sesuai !!!", 0.02)
                        time.sleep(0.7)
                        continue

                    pilih_brand = int(pilih_brand) -1
                        
                #Menu Produk Brand yang terpilih
                while True:
                    clear()
                    if 0 <= pilih_brand < len(list_brand):
                        select = list_brand[pilih_brand]
                        print("=====================================")
                        print(f"      Produk Sepatu {select.upper()}     ")
                        print("=====================================")

                        # tampilkan daftar Menu Varian
                        for a, benda in enumerate(sepatu[select], start=1):
                            print(f"[{a}] {benda['nama'].ljust(27)} | {benda['harga']:,}")
                        
                        print('\nKetik (x) untuk keluar')
                        print('-------------------------------------------')

                        pilih_sepatu = input("Pilih sepatu (nomor): ") #<<<<

                        if pilih_sepatu.lower() == "x":
                            typing("\nKembali ke menu Brand...\n", 0.02)
                            time.sleep(0.7)
                            break
                        else:            
                            if not pilih_sepatu.isdigit() or not (1 <= int(pilih_sepatu) <= len(sepatu[select])):
                                typing("\nPilihan Anda Tidak Sesuai !!!", 0.02)
                                time.sleep(0.7)
                                continue
                            
                            pilih_sepatu = int(pilih_sepatu) - 1
                            #Batas Menu Varian

                        #Menu Varian Warna Brand
                        while True:
                            clear()
                            if 0 <= pilih_sepatu < len(sepatu[select]):
                                sepatu_terpilih = sepatu[select][pilih_sepatu]
                                print("=====================================")
                                print(f"\n=== Varian warna {sepatu_terpilih['nama']} ===")
                                print("=====================================")
                                
                                backc = False
                                while True:
                                    clear()
                                    for j, var in enumerate(sepatu_terpilih['varian'], start=1):
                                        print(f"[{j}]{var['warna'].ljust(29)} | stok: {var['stok']}")

                                    print('\nketik (x) untuk keluar')
                                    print("-------------------------------------------")

                                    pilih_warna = input("\nPilih warna  : ") #<<<<

                                    if pilih_warna.lower() == "x":
                                        typing("\nKembali ke menu Produk...\n", 0.02)
                                        time.sleep(0.7)
                                        backc = True
                                        break 
                                    else:            
                                        if pilih_warna.isdigit():
                                            pilih_warna = int(pilih_warna) - 1

                                        else:
                                            continue 

                                    if 0 <= pilih_warna < len(sepatu_terpilih['varian']):
                                        varian_terpilih = sepatu_terpilih['varian'][pilih_warna]
                                        

                                        backqty = False
                                        while True:
                                            qty = input("Berapa banyak : ")

                                            if qty == 'x':
                                                typing('\nMembatalkan...', 0.02)
                                                time.sleep(0.7)
                                                backqty = True
                                                break

                                            if not qty.isdigit():
                                                typing("Mohon input pakai angka !!!", 0.02)
                                                time.sleep(0.7)
                                                print("\033[F\033[K", end="")
                                                print("\033[F\033[K", end="")
                                                continue
                                            
                                            qty = int(qty)

                                            if qty <= 0:
                                                typing("Jumlah minimal 1 !!!", 0.02)
                                                time.sleep(0.7)
                                                continue
                                            
                                            if qty > varian_terpilih['stok']:
                                                typing(f"Stok tidak cukup! Stok tersedia: {varian_terpilih['stok']}", 0.02)
                                                time.sleep(0.7)
                                                print("\033[F\033[K", end="")
                                                print("\033[F\033[K", end="")
                                                continue
                                            break
                                        if backqty:
                                            continue
                                        
                                        # KURANGI STOK sesuai qty
                                        varian_terpilih['stok'] -= qty    

                                        # Masukkan ke keranjang (ARRAY)
                                        found = False
                                        for item in keranjang:
                                            if item['nama'] == sepatu_terpilih['nama'] and item['warna'] == varian_terpilih['warna']:
                                                item['qty'] += qty     # TAMBAH QTY, BUKAN BARU
                                                found = True
                                                typing(f"""\n{sepatu_terpilih['nama']} Warna {varian_terpilih['warna']} \nberjumlah {qty} pasang \n>>> Berhasil ditambahkan ke keranjang!""", 0.02)
                                                time.sleep(0.7)
                                                exit = True
                                                break

                                        if not found:
                                            keranjang.append({
                                                'nama': sepatu_terpilih['nama'],
                                                'warna': varian_terpilih['warna'],
                                                'harga': sepatu_terpilih['harga'],
                                                'qty': qty
                                            })
                                            typing(f"""\n{sepatu_terpilih['nama']} Warna {varian_terpilih['warna']} \nberjumlah {qty} pasang \n>>> Berhasil ditambahkan ke keranjang!""", 0.02)
                                            time.sleep(0.7)
                                            exit = True
                                            break
                                        if exit:
                                            break

                                    else:
                                        typing("Pilihan warna tidak valid!", 0.02)
                                        time.sleep(0.7)
                                        break
                                if backc:
                                    break
                                if exit:
                                    break
                            else:
                                typing("Pilihan sepatu tidak valid!", 0.02)
                                time.sleep(0.7)
                                break
                        if exit:
                            break
                if exit:
                    break            
            


        elif pilihan == "2":
            while True:
                clear()
                print("=================================")
                print("     KERANJANG BELANJA ANDA      ")
                print("=================================")

                if len(keranjang) == 0:
                    typing("\n((((((Keranjang masih kosong))))))\n", 0.02)
                    time.sleep(0.7)
                    break
                    
                total = 0
                for nmr, item in enumerate(keranjang, start=1):
                    subtotal = item['harga'] * item['qty']
                    print(f"\n[{nmr}] {item['nama']} ({item['warna']})\nJumlah: {item['qty']} — Rp{subtotal}")
                    total += subtotal

                print("\n----------------------------------")
                print(f"Total sementara: Rp {total}")
                print("----------------------------------")
                print("\n[.] Pilih Nomor Untuk Mengubah Jumlah")
                print("[x] Kembali")

                pilih = input("\nMasukan Pilihan : ")

                if pilih.lower() == "x":
                    break
                
                if not pilih.isdigit() or not (1 <= int(pilih) <= len(keranjang)):
                    typing("\nPilihan tidak ada di menu !!!", 0.02)
                    time.sleep(0.7)
                    continue
                
                pilih = int(pilih)
                item = keranjang[pilih - 1]
                qty_sekarang = item['qty']

                # ====== Langsung edit jumlah ======
                while True:
                    kurangi = input(f"\nKurangi berapa? (jumlah sekarang: {qty_sekarang}) : ")

                    # batal
                    if kurangi.lower() == "x":
                        typing("Membatalkan...", 0.02)
                        time.sleep(0.7)
                        break
                    
                    # bukan angka
                    if not kurangi.isdigit():
                        typing("Input harus angka!", 0.02)
                        time.sleep(0.7)
                        print("\033[F\033[K", end="")
                        print("\033[F\033[K", end="")
                        continue
                    
                    kurangi = int(kurangi)

                    # melebihi stok keranjang
                    if kurangi > qty_sekarang:
                        typing(f"Jumlah melebihi stok keranjang! \nJumlah sekarang: {qty_sekarang}", 0.02)
                        time.sleep(0.7)
                        print("\033[F\033[K", end="")
                        print("\033[F\033[K", end="")
                        print("\033[F\033[K", end="")
                        continue
                    
                    # jika sama → hapus item
                    if kurangi == qty_sekarang:
                        keranjang.pop(pilih - 1)

                        # kembalikan stok
                        for merk in sepatu:
                            for produk in sepatu[merk]:
                                if produk['nama'] == item['nama']:
                                    for var in produk['varian']:
                                        if var['warna'] == item['warna']:
                                            var['stok'] += qty_sekarang
                                            break
                                        
                        typing(f"\n{item['nama']} ({item['warna']}) telah dihapus dari keranjang!", 0.02)
                        time.sleep(0.7)
                        break
                    
                    if kurangi < qty_sekarang:
                    
                        # kembalikan stok
                        for merk in sepatu:
                            for produk in sepatu[merk]:
                                if produk['nama'] == item['nama']:
                                    for var in produk['varian']:
                                        if var['warna'] == item['warna']:
                                            var['stok'] += kurangi
                                            break
                                        
                        item['qty'] -= kurangi
                        typing(f"\n{item['nama']} ({item['warna']}) telah dikurangi {kurangi}. \nSisa: {item['qty']}", 0.02)
                        time.sleep(0.7)
                        break
                    
 
                        
        
        elif pilihan == "3":
            clear()
            print("=================================")
            print("            CHECKOUT             ")
            print("=================================")
            if len(keranjang) == 0:
                typing("\n((((((Keranjang masih kosong))))))\n", 0.02)
                time.sleep(0.7)
                continue
            else:
                tanggal = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
                print(f"Nama    : {user}")
                print(f"Tanggal : {tanggal}\n")
                print("\n-----------------------------------")

                total = 0
                for item in keranjang:
                    subtotal = item['harga'] * item['qty']
                    print(f"\n{item['nama']} - {item['warna']}\nJumlah: {item['qty']} - Rp{subtotal}")
                    total += subtotal

                print("------------------------------------\n")
                print(f"TOTAL: Rp {total}")
                print("====================================\n")

                #konfirmasi jadi checkout atau tidak
                konfirmasi = input("\nYakin checkout? (y/n): ")
                if konfirmasi.lower() == "y":
                    keranjang.clear()
                    typing("Pesanan berhasil diproses!\nMohon segera melakukan pembayaran !!!", 0.02)
                    time.sleep(0.7)
                else:
                    typing("\nCheckout dibatalkan...\nKembali ke menu utama", 0.02)
                    time.sleep(0.7)
                

        elif pilihan == "4":
            typing(f"\nSampai jumpa {user} :* ", 0.02)
            time.sleep(0.7)
            break

        else:
            print("Input tidak valid, coba lagi!\n")