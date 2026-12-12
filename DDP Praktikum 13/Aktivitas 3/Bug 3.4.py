from menu import Menu

class Minuman(Menu):
    def __init__(self, nama, harga, stok, dingin):
        super().__init__(nama, harga, stok)
        self.dingin = dingin

    def harga_jual(self):
        if self.dingin:
            return self.harga + 2000
        return self.harga

jus = Minuman("Jus Alpukat", 8000, 5, True)
print(jus)
print("Bayar 2 gelas:", jus.harga_jual() * 2)

# Kesalahan: Pada def harga_juall(self): terjadi typo harga_juall harusnya harga_jual aja, karna di fungsi def harga_jual(self): dia hanya aktif untuk atribut harga_jual bukan harga_juall
# Perbaikan: Menghapus typo harga_juall menjadi harga_jual agar fungsi def harga_jual bisa berjalan untuk menambahkan harga jual sebanyak 2rb

