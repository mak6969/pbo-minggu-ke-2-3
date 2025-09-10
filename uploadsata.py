class Mahasiswa:
    def __init__(self, nama, kelas, nim, program_studi, fakultas, kampus):
        self.nama = nama
        self.kelas = kelas
        self.nim = nim
        self.program_studi = program_studi
        self.fakultas = fakultas
        self.kampus = kampus

    def display(self):
        print("=== Data Mahasiswa ===")
        print(f"Nama          : {self.nama}")
        print(f"Kelas         : {self.kelas}")
        print(f"NIM           : {self.nim}")
        print(f"Program Studi : {self.program_studi}")
        print(f"Fakultas      : {self.fakultas}")
        print(f"Kampus        : {self.kampus}")


# Membuat objek mahasiswa
mhs1 = Mahasiswa(
    "Makrus Fahrul Muharrom",
    "2024 A",
    "24091397017",
    "Manajemen Informatika",
    "Vokasi",
    "Universitas Negeri Surabaya"
)

# Menampilkan data mahasiswa
mhs1.display()
