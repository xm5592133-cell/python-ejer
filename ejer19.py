nombre = input("Nombre del estudiante: ")
programa = input("Programa: ")

suma = 0
for i in range(1,6):
    nota = float(input(f"Nota {i}: "))
    suma += nota

promedio = suma / 5

print("Nombre:", nombre)
print("Programa:", programa)
print("Promedio final:", promedio)
