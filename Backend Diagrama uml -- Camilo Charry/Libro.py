from Producto import Producto

class Libro(Producto):
    def __init__(self, precio, titulo, autor, editorial, año, preferencias, genero):
        super().__init__(precio, titulo, autor, editorial, año, preferencias)
        self.genero = genero