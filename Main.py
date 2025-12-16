from barang import Barang, BarangDiskon
from transaksi import tambah_barang, tampilkan_keranjang, hitung_total

while True:
    print("\n=== SISTEM KASIR SEDERHANA ===")
    print("1. Tambah Barang")
    print("2. Tambah Barang Diskon")
    print("3. Lihat Keranjang")
    print("4. Bayar")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        nama = input("Nama barang: ")
        harga = int(input("Harga barang: "))
        barang = Barang(nama, harga)
        tambah_barang(barang)
        print("Barang berhasil ditambahkan")

    elif pilihan == "2":
        nama = input("Nama barang: ")
        harga = int(input("Harga barang: "))
        diskon = int(input("Diskon (%): "))
        barang = BarangDiskon(nama, harga, diskon)
        tambah_barang(barang)
        print("Barang diskon berhasil ditambahkan")

    elif pilihan == "3":
        tampilkan_keranjang()

    elif pilihan == "4":
        tampilkan_keranjang()
        total = hitung_total()
        print(f"Total bayar: Rp{total}")
        print("Terima kasih sudah berbelanja!")
        break

    elif pilihan == "5":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
