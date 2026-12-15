
# Clase que administra los productos y clientes

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_informacion(self):
        print(f"\nRestaurante: {self.nombre}")

        print("\nProductos registrados:")
        for producto in self.productos:
            print(producto.mostrar_info())

        print("\nClientes registrados:")
        for cliente in self.clientes:
            print(cliente.mostrar_info())

    def __str__(self):
        return f"Restaurante: {self.nombre}"
