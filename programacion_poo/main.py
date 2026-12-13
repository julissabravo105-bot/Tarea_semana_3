from mascota import Mascota

print("REGISTRO DE MASCOTAS")

# Registro de la primera mascota
print("\nIngrese los datos de la primera mascota")

nombre1 = input("Nombre: ")
especie1 = input("Especie: ")
edad1 = int(input("Edad: "))

mascota1 = Mascota(nombre1, especie1, edad1)


print("\nIngrese los datos de la segunda mascota")

nombre2 = input("Nombre: ")
especie2 = input("Especie: ")
edad2 = int(input("Edad: "))

mascota2 = Mascota(nombre2, especie2, edad2)


print("\n===== MASCOTA 1 =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n===== MASCOTA 2 =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()