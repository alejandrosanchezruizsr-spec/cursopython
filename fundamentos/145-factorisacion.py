edad = int(input("Ingresa tu edad: "))

while edad < 0 or edad > 120:
    print("Edad no valida. Intenta de nuevo.")
    edad = int(input("Ingresa tu edad: "))

print("Edad valida:", edad)