from abc import ABC, abstractmethod

# ABSTRACT CLASS
class BaseBarang(ABC):
    @abstractmethod
    def display_info(self):
        pass


# MIXIN
class DiskonMixin:
    def hitung_diskon(self, harga):
        return harga * 0.9


# CLASS BARANG
class Barang(BaseBarang, DiskonMixin):
    def __init__(self, nama, stok, harga):
        self.__nama = nama
        self.__stok = stok
        self.__harga = harga

    # ENKAPSULASI (Getter & Setter)
    def get_nama(self):
        return self.__nama

    def set_nama(self, nama):
        self.__nama = nama

    def get_stok(self):
        return self.__stok

    def update_stok(self, jumlah):
        self.__stok += jumlah

    def get_harga(self):
        return self.__harga

    # IMPLEMENT ABSTRACT METHOD
    def display_info(self):
        print(f"Nama: {self.__nama}, Stok: {self.__stok}, Harga: {self.__harga}")


# CLASS INVENTARIS
class Inventaris:
    def __init__(self):
        self.daftar_barang = []

    def tambah_barang(self, barang):
        self.daftar_barang.append(barang)

    def hapus_barang(self, nama):
        self.daftar_barang = [b for b in self.daftar_barang if b.get_nama() != nama]

    def tampilkan(self):
        for barang in self.daftar_barang:
            barang.display_info()


# TEST PROGRAM
inv = Inventaris()

b1 = Barang("Laptop", 10, 7000000)
b2 = Barang("Mouse", 50, 200000)

inv.tambah_barang(b1)
inv.tambah_barang(b2)

inv.tampilkan()

def hapus_barang(self, nama):
    ditemukan = False
    for barang in self.daftar_barang:
        if barang.get_nama() == nama:
            self.daftar_barang.remove(barang)
            ditemukan = True
            print(f"Barang '{nama}' berhasil dihapus.")
            break
    
    if not ditemukan:
        print(f"Barang '{nama}' tidak ditemukan.")

        def tampilkan(self):
    if not self.daftar_barang:
        print("Inventaris kosong.")
        return

    print("\n=== DAFTAR BARANG ===")
    no = 1
    for barang in self.daftar_barang:
        print(f"\nBarang ke-{no}")
        barang.display_info()
        no += 1

print("\nSetelah update stok:")
b1.update_stok(5)
inv.tampilkan()