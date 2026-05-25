# =====================================
# APLIKASI KASIR SEDERHANA
# =====================================

# daftar menu
menu_makanan = {
    "Nasi Goreng": 15000,
    "Mie Ayam": 12000,
    "Bakso": 13000,
    "Es Teh": 5000,
    "Jus Jeruk": 8000
}

# list untuk menyimpan pesanan
pesanan = []


# =====================================
# FUNCTION LIHAT MENU
# =====================================
def lihat_menu():
    print("\n===== DAFTAR MENU =====")
    no = 1
    for nama, harga in menu_makanan.items():
        print(f"{no}. {nama} - Rp{harga}")
        no += 1


# =====================================
# FUNCTION TAMBAH PESANAN
# =====================================
def tambah_pesanan():
    lihat_menu()

    pilihan = int(input("\nMasukkan nomor menu: "))
    jumlah = int(input("Masukkan jumlah beli: "))

    daftar_menu = list(menu_makanan.items())

    if pilihan >= 1 and pilihan <= len(daftar_menu):
        nama_menu = daftar_menu[pilihan - 1][0]
        harga_menu = daftar_menu[pilihan - 1][1]

        subtotal = harga_menu * jumlah

        pesanan.append({
            "nama": nama_menu,
            "harga": harga_menu,
            "jumlah": jumlah,
            "subtotal": subtotal
        })

        print("Pesanan berhasil ditambahkan!")
    else:
        print("Pilihan tidak tersedia!")


# =====================================
# FUNCTION CETAK STRUK
# =====================================
def cetak_struk():
    print("\n========== STRUK BELANJA ==========")

    total = 0

    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    for item in pesanan:
        print(f"{item['nama']} x{item['jumlah']} = Rp{item['subtotal']}")
        total += item['subtotal']


    if total >= 50000:
        diskon = total * 0.1  # 10%

    total_bayar = total - diskon

    print("----------------------------------")
    print(f"Total      : Rp{total}")
    print(f"Diskon     : Rp{int(diskon)}")
    print(f"Total Bayar: Rp{int(total_bayar)}")
    print("==================================")


# =====================================
# PROGRAM UTAMA
# =====================================
while True:
    print("\n====== MENU KASIR ======")
    print("1. Lihat Menu")
    print("2. Tambah Pesanan")
    print("3. Cetak Struk")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        lihat_menu()

    elif pilih == "2":
        tambah_pesanan()

    elif pilih == "3":
        cetak_struk()

    elif pilih == "4":
        print("Terima kasih telah menggunakan aplikasi kasir.")
        break

    else:
        print("Menu tidak tersedia!")