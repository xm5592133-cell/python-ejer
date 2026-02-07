total = 0

for i in range(1,5):
    precio = float(input(f"Precio artículo {i}: "))
    cantidad = int(input("Cantidad: "))
    total += precio * cantidad

iva = total * 0.19
print("Subtotal:", total)
print("IVA:", iva)
print("Total:", total + iva)
