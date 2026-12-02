def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))

            if minimo <= numero <= maximo:
                return numero
            else:
                print(f"Error: ingresa un número entre {minimo} y {maximo}.")

        except ValueError:
            print("Error: debes ingresar un número entero.")


# Ejemplo de uso
edad = pedir_entero("Ingresa tu edad: ", 1, 100)

print("El número ingresado es:", edad)