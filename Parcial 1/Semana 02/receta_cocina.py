
# Creamos la clase RecetaCocina
class RecetaCocina:

    # Constructor con tres atributos
    def __init__(self, nombre, tiempo_minutos, dificultad):
        self.nombre = nombre
        self.tiempo_minutos = tiempo_minutos
        self.dificultad = dificultad

    # Metodo para mostrar la informacion de la receta
    def mostrar_receta(self):
        print("Nombre:", self.nombre)
        print("Tiempo de preparacion:", self.tiempo_minutos, "minutos")
        print("Dificultad:", self.dificultad)

    # Metodo para cocinar la receta
    def cocinar(self):
        print("Preparando:", self.nombre)
        print("La receta esta lista para servir.")


# Creamos dos objetos
receta1 = RecetaCocina("Ensalada de frutas", 15, "Facil")
receta2 = RecetaCocina("Arroz con pollo", 45, "Intermedia")


# Utilizamos el primer objeto
print("===== RECETA 1 =====")
receta1.mostrar_receta()
receta1.cocinar()

print()

# Utilizamos el segundo objeto
print("===== RECETA 2 =====")
receta2.mostrar_receta()
receta2.cocinar()
