class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("Sonido: Guau guau")
        elif self.especie.lower() == "gato":
            print("Sonido: Miau miau")
        else:
            print("La mascota hace un sonido.")