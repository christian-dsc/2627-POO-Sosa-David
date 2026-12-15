
# Clase que representa los productos del restaurante

class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_info(self):
        return f"{self.nombre} - {self.categoria} - ${self.precio}"

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
