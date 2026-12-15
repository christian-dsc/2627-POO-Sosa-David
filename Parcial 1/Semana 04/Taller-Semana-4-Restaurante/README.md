
# Sistema de Gestion de Restaurante

**Nombre del estudiante:** Christian David Sosa Cabrera 
**Asignatura:** Programacion Orientada a Objetos  
**Universidad:** Universidad Estatal Amazonica

## Descripcion del proyecto

Este proyecto consiste en un sistema basico de gestion de restaurante desarrollado en Python.

El programa permite registrar productos y clientes, guardar su informacion y mostrar los datos en la consola. Para realizarlo se utilizaron clases y objetos aplicando los conceptos de Programacion Orientada a Objetos.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

## Clases utilizadas

### Producto
Representa los platos y bebidas del restaurante.

Atributos:
- nombre
- precio
- categoria

Metodos:
- mostrar_info()
- __str__()

### Cliente
Representa a las personas registradas en el restaurante.

Atributos:
- nombre
- correo

Metodos:
- mostrar_info()
- __str__()

### Restaurante
Se encarga de administrar los productos y clientes.

Atributos:
- nombre
- productos
- clientes

Metodos:
- agregar_producto()
- agregar_cliente()
- mostrar_informacion()
- __str__()

## Funcionamiento

El archivo main.py es el encargado de ejecutar el programa. Desde alli se crean los objetos, se agregan al restaurante y se muestra la informacion registrada.

## Reflexion

Considero que organizar un programa por modulos es importante porque permite tener el codigo mas ordenado y facilita encontrar cada parte cuando se necesita hacer algun cambio. Tambien ayuda a que cada clase tenga una responsabilidad diferente y que el programa sea mas facil de entender.

## Como ejecutar el programa

Desde la carpeta restaurante_app, ejecutar:

```bash
python main.py
```
