def mostrar_menu():
    print("\n--- CAJERO AUTOMÁTICO ---")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")


def retirar(saldo, monto):
    if monto > saldo:
        print("Saldo insuficiente")
    elif monto <= 0:
        print("Monto no válido")
    else:
        saldo -= monto
        print("Retiro exitoso")
    return saldo

def depositar(saldo, monto):
    if monto > 0:
        saldo += monto
        print("Depósito exitoso")
    else:
        print("Monto no válido")
    return saldo

def main():
    saldo = 1000

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("Su saldo es:", saldo)

        elif opcion == "2":
            monto = float(input("Ingrese el monto a retirar: "))
            saldo = retirar(saldo, monto)

        elif opcion == "3":
            monto = float(input("Ingrese el monto a depositar: "))
            saldo = depositar(saldo, monto)

        elif opcion == "4":
            print("Gracias por utilizar el cajero")
            break

        else:
            print("Opción incorrecta")


main()