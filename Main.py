daftar_buku = []
nomor_berikutnya = 1
KAPASITAS = 100
FILE = "buku.txt"

class Buku:
    def __init__(self, nomor, judul, penulis, status):
        self.nomor = nomor
        self.judul = judul
        self.penulis = penulis
        self.status = status

def simpan_data():
    try:
        f = open(FILE, "w")
        for b in daftar_buku:
            baris = str(b.nomor) + "|"
            baris += b.judul + "|"
            baris += b.penulis + "|"
            baris += b.status + "\n"
            f.write(baris)
        f.close()
    except:
        pass

def muat_data():
    global nomor_berikutnya
    try:
        f = open(FILE, "r")
        for baris in f:
            baris = baris.strip()
            if baris == "":
                continue
            data = baris.split("|")
            if len(data) == 4:
                nomor = int(data[0])
                judul = data[1]
                penulis = data[2]
                status = data[3]
                buku_baru = Buku(nomor, judul, penulis, status)
                daftar_buku.append(buku_baru)
                if nomor + 1 > nomor_berikutnya:
                    nomor_berikutnya = nomor + 1
        f.close()
    except FileNotFoundError:
        isi_data_awal()
        simpan_data()
    except:
        pass

def isi_data_awal():
    tambah_awal("Laskar Pelangi", "Andrea Hirata")
    tambah_awal("Bumi", "Tere Liye")
    tambah_awal("Bulan", "Tere Liye")
    tambah_awal("Negeri 5 Menara", "Ahmad Fuadi")
    tambah_awal("Dilan 1990", "Pidi Baiq")
    tambah_awal("Ronggeng Dukuh Paruk", "Ahmad Tohari")
    tambah_awal("Bumi Manusia", "Pramoedya Ananta Toer")
    tambah_awal("Hujan", "Tere Liye")
    tambah_awal("Perahu Kertas", "Dewi Lestari")
    tambah_awal("Sang Pemimpi", "Andrea Hirata")

def tambah_awal(judul, penulis):
    global nomor
