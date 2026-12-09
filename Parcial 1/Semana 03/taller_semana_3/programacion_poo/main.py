
# Programa principal
# Programacion Orientada a Objetos

from mascota import Mascota

print("Registro de mascotas")

# Datos de la primera mascota
print("\nPrimera mascota")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = int(input("Ingrese la edad: "))

# Creamos el primer objeto
mascota1 = Mascota(nombre1, especie1, edad1)

# Datos de la segunda mascota
print("\nSegunda mascota")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = int(input("Ingrese la edad: "))

# Creamos el segundo objeto
mascota2 = Mascota(nombre2, especie2, edad2)

# Mostramos la informacion
print("\nInformacion de las mascotas")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
