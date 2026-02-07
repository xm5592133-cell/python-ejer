venta = float(input("Monto de la venta: "))
iva = venta * 0.19
total = venta + iva
pago = float(input("Pago del cliente: "))

cambio = pago - total

print("IVA:", iva)
print("Total a pagar:", total)
print("Cambio:", cambio)
