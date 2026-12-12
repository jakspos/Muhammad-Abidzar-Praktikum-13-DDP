from menu import Menu

class Makanan(Menu):
    def __init__(self, nama, harga, stok, pedas):
        super().__init__(nama, harga, stok)
        self.pedas = pedas

mie = Makanan("Mie Ayam", 13000, 5, 1)
print(mie)

# Kesalahan: Pada super().__init__(self, nama, harga, stok) terjadi tumpukan self dengan def __init__(self, nama, harga, stok, pedas):, Jadi python membacanya 5 argumen bukan 4
# Perbaikan: Pada super().__init__(self, nama, harga, stok) dihapuskan objek self agar argumen tidak menumpuk, Jadi python hanya membaca 4 argumen bukan 5
