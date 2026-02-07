salario = float(input("Salario del empleado: "))
ahorro = float(input("Ahorro mensual: "))

eps = salario * 0.125
pension = salario * 0.16
total = salario - eps - pension - ahorro

print("EPS:", eps)
print("Pensión:", pension)
print("Total a recibir:", total)
