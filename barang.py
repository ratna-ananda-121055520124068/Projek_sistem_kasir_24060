class Barang:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

    def info(self):
        return f"{self.nama} - Rp{self.harga}"


class BarangDiskon(Barang):
    def __init__(self, nama, harga, diskon):
        super().__init__(nama, harga)
        self.diskon = diskon

    def harga_setelah_diskon(self):
        return self.harga - (self.harga * self.diskon / 100)

    def info(self):
        return f"{self.nama} - Rp{self.harga} (Diskon {self.diskon}%)"
