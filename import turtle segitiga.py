import turtle

class MyTurtle:
    def __init__(self, color, shape):
        self.t = turtle.Turtle()
        self.t.color(color)
        self.t.shape(shape)

    def maju(self, jarak):
        self.t.forward(jarak)

    def putar_kanan(self, sudut):
        self.t.right(sudut)

    def putar_kiri(self, sudut):
        self.t.left(sudut)

    def buat_segitiga(self, ukuran):
        # Putar dulu biar ujung segitiga ada di atas
        self.putar_kiri(60)
        for _ in range(3):
            self.maju(ukuran)
            self.putar_kanan(120)

    def selesai(self):
        turtle.done()

# Membuat objek turtle
turtle1 = MyTurtle("red", "turtle")

# Menggambar segitiga dengan ujung di atas
turtle1.buat_segitiga(150)

# Menyelesaikan gambar
turtle1.selesai()
