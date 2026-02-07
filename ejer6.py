compra = float(input("Valor de la compra: "))

descuento = compra * 0.10
subtotal = compra - descuento
iva = subtotal * 0.19
total = subtotal + iva

print("Descuento:", descuento)
print("IVA:", iva)
print("Total a pagar:", total)
