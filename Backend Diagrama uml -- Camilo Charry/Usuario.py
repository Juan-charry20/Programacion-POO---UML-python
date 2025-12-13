class Usuario:
    def __init__(self, nombre, apellido, N_de_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.N_de_cuenta = N_de_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password
        
    def enviar_sugerencia(self):
        print(f"El usuario {self.nombre} {self.apellido} envio una sugerencia")
        
    def leer(self):
        print(f"El usuario {self.nombre} {self.apellido} está leyendo ")
        
    def comprar(self):
        print(f"El usuario {self.nombre} {self.apellido} acaba de comprar un Articulo")
        
    def vender(self):
        print(f"Se envio un producto al usuario {self.nombre} {self.apellido}")
        
    def realizar_reclamación(self):
        print(f"El usuario {self.nombre} {self.apellido} realizo una reclamacion ")