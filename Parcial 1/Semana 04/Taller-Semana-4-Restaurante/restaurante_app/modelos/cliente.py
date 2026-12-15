
# Clase que representa a los clientes del restaurante

class Cliente:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def mostrar_info(self):
        return f"{self.nombre} - {self.correo}"

    def __str__(self):
        return f"Cliente: {self.nombre}"
