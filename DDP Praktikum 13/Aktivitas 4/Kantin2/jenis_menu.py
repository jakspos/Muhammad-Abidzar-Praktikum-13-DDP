# Mengimport class Menu sebagai class induk dari modul menu 
from menu import Menu

# Menciptakan class bernama Makanan dengan tambahan class induk
class Makanan(Menu):

    # Menciptakan method untuk menyimpan nilai pada parameter yang dibuat
    def __init__(self, nama, harga, stok, pedas):
        # Memanggil __init__ milik class induk Menu agar atribut nama, harga, stok ikut dibuat
        super().__init__(nama, harga, stok)
        # Menyimpan nilai parameter pedas ke dalam atribut self.pedas
        self.pedas = pedas

    # Menimpa method jenis dari class induk untuk menentukan jenis makanan
    def jenis(self):
        # Mengembalikan teks Makanan
        return "Makanan"

    # Menimpa method __str__ dari class induk untuk menentukan dan menampilkan tingkat kepedasan
    def __str__(self):
        # Mengembalikan teks format menu dari class induk ditambah keterangan level pedas  
        return super().__str__() + " pedas " + str(self.pedas)

# Menciptakan class bernama Minuman dengan tambahan class induk
class Minuman(Menu):
    # Menambahkan class atribut tambah biaya jika ingin menambahkan es
    TAMBAHAN_ES = 2000

    # Menciptakan method untuk menyimpan nilai pada parameter yang dibuat 
    def __init__(self, nama, harga, stok, dingin):
        # Memanggil __init__ milik class induk Menu agar atribut nama, harga, stok ikut dibuat
        super().__init__(nama, harga, stok)
        # Menyimpan nilai parameter dingin ke dalam atribut self.dingin
        self.dingin = dingin

    # Menimpa method jenis dari class induk untuk menentukan jenis Minuman
    def jenis(self):
        # Mengembalikan teks Minuman
        return "Minuman"

    # Menimpa method harga_jual dari class induk untuk menentukan harga jual Minuman
    def harga_jual(self):
        # Mengecek jika minumannya dingin
        if self.dingin:
            # Mengembalikan harga jual dari class induk ditambah biaya tambahan es
            return super().harga_jual() + Minuman.TAMBAHAN_ES
        # Mengembalikan harga jual normal dari class induk jika tidak dingin
        return super().harga_jual()

# --- TAMBAHAN BONUS: CLASS MENUPROMO ---
# Menciptakan class bernama MenuPromo dengan tambahan class induk Menu
class MenuPromo(Menu):

    # Menciptakan method untuk menyimpan nilai pada parameter yang dibuat (termasuk diskon dalam persen)
    def __init__(self, nama, harga, stok, diskon):
        # Memanggil __init__ milik class induk Menu agar atribut nama, harga, stok ikut dibuat
        super().__init__(nama, harga, stok)
        # Menyimpan nilai parameter diskon ke dalam atribut self.diskon
        self.diskon = diskon

    # Menimpa method jenis dari class induk untuk menentukan jenis Promo
    def jenis(self):
        # Mengembalikan teks Promo
        return "Promo"

    # Menimpa method harga_jual dari class induk untuk menghitung harga setelah dipotong diskon
    def harga_jual(self):
        # Mengambil harga normal dari class induk
        harga_awal = super().harga_jual()
        # Menghitung nominal potongan diskon dan mengembalikan harga akhir dalam bilangan bulat
        potongan = harga_awal * (self.diskon / 100)
        return int(harga_awal - potongan)

    # Menimpa method __str__ dari class induk untuk menampilkan keterangan diskon
    def __str__(self):
        # Mengembalikan teks format menu dari class induk ditambah info persentase diskon
        return super().__str__() + f" (Diskon {self.diskon}%)"

# Mengecek apakah file ini bisa dijalankan langsung sebagai program utama
if __name__ == "__main__":

    # Membuat objek nasi dari class Makanan
    nasi = Makanan("Nasi Goreng", 15000, 5, 2)
    # Membuat objek es_teh dari class Minuman
    es_teh = Minuman("Es Teh", 3000, 5, True)
    # Membuat objek paket_hemat dari class MenuPromo (diskon 20%)
    paket_hemat = MenuPromo("Paket Ayam Geprek", 20000, 4, 20)

    # Mencetak objek nasi
    print(nasi)
    # Mencetak es_teh beserta harga jualnya
    print(es_teh, "| Harga jual:", es_teh.harga_jual())
    # Mencetak paket_hemat beserta harga jual setelah diskon
    print(paket_hemat, "| Harga jual:", paket_hemat.harga_jual())