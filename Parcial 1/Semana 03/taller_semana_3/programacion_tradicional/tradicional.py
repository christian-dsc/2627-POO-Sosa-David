
# Programa de registro de mascotas
# Programacion Tradicional

# Funcion para registrar una mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion
def mostrar_informacion(nombre, especie, edad):
    print("\nInformacion de la mascota")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
print("Registro de mascotas")

nombre, especie, edad = registrar_mascota()

mostrar_informacion(nombre, especie, edad)
