from datetime import datetime

nombre = input("Ingrese su nombre: ")
direccion = input("Ingrese su dirección: ")
anio_nacimiento = int(input("Ingrese su año de nacimiento: "))

anio_actual = datetime.now().year
edad = anio_actual - anio_nacimiento

print("Nombre:", nombre)
print("Dirección:", direccion)
print("Edad:", edad, "años")
