precio = float(input("Precio unitario: "))
cantidad = int(input("Cantidad: "))

subtotal = precio * cantidad
iva = subtotal * 0.19
total = subtotal + iva

print("Subtotal:", subtotal)
print("IVA:", iva)
print("Precio neto:", total)
