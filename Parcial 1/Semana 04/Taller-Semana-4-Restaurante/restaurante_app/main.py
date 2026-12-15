
# Archivo principal del sistema

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creamos el restaurante
mi_restaurante = Restaurante("El Buen Sabor")

# Creamos los productos
producto1 = Producto("Hamburguesa", 5.00, "Comida")
producto2 = Producto("Pizza", 8.00, "Comida")
producto3 = Producto("Jugo de naranja", 2.00, "Bebida")

# Creamos los clientes
cliente1 = Cliente("David Sosa", "david@gmail.com")
cliente2 = Cliente("Maria Lopez", "maria@gmail.com")

# Agregamos los productos al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_producto(producto3)

# Agregamos los clientes al restaurante
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostramos la información
print("SISTEMA DE GESTION DE RESTAURANTE")
print(mi_restaurante)
mi_restaurante.mostrar_informacion()

# Mostramos algunos objetos
print("\nEjemplo de objetos:")
print(producto1)
print(cliente1)
