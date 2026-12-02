
fecha = input("Ingresa una fecha (dd-mm-aaaa): ")

partes = fecha.split("-")

fecha_nueva = "/".join([partes[2], partes[1], partes[0]])

print("Fecha modificada:", fecha_nueva)
