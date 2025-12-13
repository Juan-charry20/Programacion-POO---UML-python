class Producto:
    
    def __init__(self, precio, titulo, autor, editorial, año, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor 
        self.editorial = editorial
        self.año = año
        self.preferencias = preferencias
    
    def vender(self):
        print(f"El libro se vendio en: {self.precio}")
        
    def comprar(self):
        print(f"El cliente compró un libro con un precio de: {self.precio}")
        
    def ver_catálogo(self):
        print(f"El cliente ve el catálogo por el año de edición {self.año}")