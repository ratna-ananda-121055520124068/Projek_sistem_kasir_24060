keranjang = []

def tambah_barang(barang):
    keranjang.append(barang)

def hitung_total():
    total = 0
    for barang in keranjang:
        if hasattr(barang, "harga_setelah_diskon"):
            total += barang.harga_setelah_diskon()
        else:
            total += barang.harga
    return total

def tampilkan_keranjang():
    if not keranjang:
        print("Keranjang masih kosong")
    else:
        for i, barang in enumerate(keranjang, start=1):
            print(f"{i}. {barang.info()}")
