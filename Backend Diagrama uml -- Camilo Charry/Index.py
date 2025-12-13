#****************************IMPORTAR CLASES AL INDEX**********************************

from Producto import Producto
from Libro import Libro
from Revista import Revista
from Articulo_Segunda_Mano import Articulo_Segunda_Mano
from Articulo_Online import Articulo_Online
from Novedades import Novedades
from Usuario import Usuario
from Editorial import Editorial
from Procesador import Procesador
from Servidor import Servidor
from Indexador import Indexador
from Recolector import Recolector
from Hilo import Hilo

#*******************************CODIGO PRINCIPAL********************************

print("==== Productos ====")
print()
producto = Producto(30.12, "Cuento", "Autor Base", "Editores", 2020, ["Fantasia"])
producto.ver_catálogo()

libro = Libro(50.20, "Cien Años de Soledad", "García Márquez", "Editorial Sudamericana", 1967, ["Clásico", "Realismo Mágico"], "Novela")
libro.comprar()

revista = Revista(5.99, "El desafio the box", "caracol tv", "caracol", 2025, ["desafios"], "entretenimiento")
revista.vender()

articulo_segunda_mano = Articulo_Segunda_Mano(15.65, "Libro de java Usado", "Varios Autores", "Pearson", 2010, ["Académico"], "exelente", "programacion", "juan camilo")

articulo_online = Articulo_Online(7.50, "mecanica basica", "engranajes y aceites", "vin diesel", 2018, ["mecanica"], "mecanico")
articulo_online.publicar()

novedad = Novedades(80.99, "El Futuro de la AI", "Dr. Jhon", "Open AI", 2025, ["Tecnologia"], "Lanzamiento", "Inteligencia Artificial")
novedad.cambiar_clasificacion("Mas recientes")


print("\n" + "-"*60)

#********************************CREACION DE OBJECTOS************************************
print("==== Actores y Sistemas ====")
print()
usuario = Usuario("Juan", "Camilo", "123456", "Av 15-43", "juan.k._", "password: ********")
print("Usuario: Juan Camilo\nLogin: @juan.k._\nPassword: ********\n")
editorial = Editorial("Penguin random house", "Av 54-452", "320-1234567")
print("Editorial: Penguin random house\nDireccion: Av 54-452\nTel: 320-1234567")
procesador = Procesador()
servidor = Servidor()
indexador = Indexador()
recolector = Recolector()
hilo = Hilo()

print("\n" + "-"*60)

print("==== Compras ====")
print()
usuario.comprar()
servidor.envia_datos_de_compra()
procesador.realizar_cobro()
libro.comprar()

print("\n" + "-"*60)

print("==== Ventas ====")
print()
editorial.vender()
servidor.envia_datos_de_venta()
procesador.mandar_datos_de_venta()
procesador.realizar_pago()
revista.vender()

print("\n" + "-"*60)

print("==== Sugerencias ====")
print()
usuario.enviar_sugerencia()
servidor.envia_sugerencia()
procesador.envia_sugerencia_administrador()

print("\n" + "-"*60)

print("==== Mantenimientos y Búsquedas ====")
print()
servidor.muestra_pagina()
hilo.busca_novedades()
recolector.envia_novedades()

indexador.actualiza_almacen()
procesador.modificar_stock() 
procesador.actualiza_Catalogo() 

procesador.realiza_busqueda()
indexador.envia_resultado_busqueda()