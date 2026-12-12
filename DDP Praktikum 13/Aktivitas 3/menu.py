def rupiah(angka):
    
    """Mengubah 15000 menjadi teks 'Rp15.000'."""
    return "Rp" + f"{angka:,}".replace(",", ".")

class Menu:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self._stok = stok
        self.terjual = 0

    def sisa_stok(self):
        return self._stok

    def kurangi_stok(self, jumlah):
        if 0 < jumlah <= self._stok:
            self._stok -= jumlah
            self.terjual += jumlah
            return True
        return False

    def harga_jual(self):
        return self.harga

    def jenis(self):
        return "Menu"

    def __str__(self):
        return (f"{self.jenis():<8} {self.nama:<12}"
                f"{rupiah(self.harga_jual()):>9} (stok {self._stok})")