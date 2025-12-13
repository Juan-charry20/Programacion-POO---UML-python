from Producto import Producto

class Articulo_Segunda_Mano(Producto):
    def __init__(self, precio, titulo, autor, editorial, año, preferencias, clasificacion, tema, vendedor):
        super().__init__(precio, titulo, autor, editorial, año, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema
        self.vendedor = vendedor