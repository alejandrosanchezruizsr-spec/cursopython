precio = 350
descuento = precio * 0.15
precio_descuento = precio - descuento
iva = precio_descuento * 0.12
precio_final = precio_descuento + iva

print(round(precio_final, 2))