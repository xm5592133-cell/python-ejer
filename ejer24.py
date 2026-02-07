monto = float(input("Ingrese el monto del préstamo: "))

tasa_anual = 0.05
plazo_anios = 5

interes_anual = monto * tasa_anual
interes_trimestre = interes_anual / 4
interes_mensual = interes_anual / 12
interes_total = monto * tasa_anual * plazo_anios
total_pagar = monto + interes_total

print("Intereses en un año:", interes_anual)
print("Intereses en el tercer trimestre:", interes_trimestre)
print("Intereses en el primer mes:", interes_mensual)
print("Total a pagar con intereses:", total_pagar)
