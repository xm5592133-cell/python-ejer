altura_base = 7
tiempo_base = 5  

altura_deseada = float(input("Ingrese la altura a subir en metros: "))

tiempo = (altura_deseada * tiempo_base) / altura_base
print("Tiempo estimado:", tiempo, "horas")
