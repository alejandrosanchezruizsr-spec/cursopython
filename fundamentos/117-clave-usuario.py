# Crea un mini sistema de acceso
usuario = input("Ingrese su usuario: ")
clave = input("Ingrese su clave: ")

if usuario == "admin" and clave == "1234":
    print("Acceso concedido")
elif usuario == "admin":
    print("Clave incorrecta")
else:
    print("Usuario desconocido")