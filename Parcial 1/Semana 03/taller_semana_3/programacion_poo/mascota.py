
# Clase Mascota
# Programacion Orientada a Objetos

class Mascota:

    # Atributos de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para mostrar el sonido
    def hacer_sonido(self):
        print("La mascota hace un sonido.")
